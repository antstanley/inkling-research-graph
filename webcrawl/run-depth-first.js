// Follow cited documents after their source reviews, independently of the breadth-first queue.
(async function runDepthFirst(tools, database, fetch, read) {
  const quote = (value) => "'" + String(value).replace(/'/g, "'\\''") + "'";
  const chain = async (command, target) => {
    const parts = ["python3", "-B", "webcrawl/chains.py", "--db", database, command];
    if (target) parts.push(target);
    const result = await tools.exec_command({cmd: parts.map(quote).join(" "), max_output_tokens: 12000});
    if (result.exit_code !== 0) throw new Error(result.output);
    return result.output;
  };
  const outcomes = [];
  while (true) {
    await chain("extend-reviewed");
    const current = JSON.parse(await chain("candidates"));
    if (Number(current.position) >= current.max_depth) return {stop: `depth ${current.max_depth}`, outcomes};
    let added = false;
    for (const candidate of current.candidates) {
      if (!candidate.review_note) {
        const url = candidate.target;
        if (candidate.retrieval_state !== "extracted") {
          const fetched = await fetch(tools, database, 1, [url]);
          if (!fetched.some(([, status]) => status === 200)) continue;
        }
        while (true) {
          const reviewed = await read(tools, database, 6, true, [url]);
          if (reviewed.some(({status}) => status === "reviewed")) {
            added = true;
            break;
          }
          if (!reviewed.length || reviewed.every(({status}) => status === "Sol unavailable" || status === "transport error")) break;
        }
        if (!added) continue;
      }
      await chain("append", candidate.target);
      outcomes.push({position: Number(current.position) + 1, resource: candidate.target});
      added = true;
      break;
    }
    if (!added) {
      const branch = JSON.parse(await chain("backtrack"));
      if (!branch.backtracked) return {stop: "available technical branches exhausted", outcomes};
      outcomes.push({backtrackedTo: branch.position, branch: branch.branch});
    }
  }
})
