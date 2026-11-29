// Follow cited documents after their source reviews, independently of the breadth-first queue.
(async function runDepthFirst(tools, database, fetch, read, onProgress = () => {}) {
  const quote = (value) => "'" + String(value).replace(/'/g, "'\\''") + "'";
  const chain = async (command, target) => {
    const parts = ["python3", "-B", "webcrawl/chains.py", "--db", database, command];
    if (target) parts.push(target);
    let result = await tools.exec_command({cmd: parts.map(quote).join(" "), max_output_tokens: 12000});
    let output = result.output;
    while (result.session_id) {
      result = await tools.write_stdin({session_id: result.session_id, chars: "", yield_time_ms: 1000, max_output_tokens: 12000});
      output += result.output;
    }
    if (result.exit_code !== 0) throw new Error(output);
    return output;
  };
  const outcomes = [];
  const report = async (event) => {
    outcomes.push(event);
    await onProgress(event);
  };
  while (true) {
    const before = JSON.parse(await chain("candidates"));
    await chain("extend-reviewed");
    const current = JSON.parse(await chain("candidates"));
    if (Number(current.position) > Number(before.position)) {
      await report({position: Number(current.position), resource: current.leaf});
    }
    if (Number(current.position) >= current.max_depth) return {stop: `depth ${current.max_depth}`, outcomes};
    if (!current.candidates.length && ["pending", "retry"].includes(current.leaf_retrieval_state)) {
      if (current.leaf_ready_at > Date.now() / 1000) {
        return {stop: "publisher retry pending", retryAt: current.leaf_ready_at, outcomes};
      }
      const fetched = await fetch(tools, database, 1, [current.leaf]);
      if (fetched.some(([, status]) => status === 200)) continue;
      const afterFetch = JSON.parse(await chain("candidates"));
      if (afterFetch.leaf_ready_at > Date.now() / 1000) {
        return {stop: "publisher retry pending", retryAt: afterFetch.leaf_ready_at, outcomes};
      }
    }
    let added = false;
    for (const candidate of current.candidates) {
      if (!candidate.review_note) {
        if (candidate.ready_at > Date.now() / 1000) continue;
        const url = candidate.target;
        if (candidate.retrieval_state !== "extracted") {
          const fetched = await fetch(tools, database, 1, [url]);
          if (!fetched.some(([, status]) => status === 200)) continue;
        }
        while (true) {
          const reviewed = await read(tools, database, 14, true, [url]);
          if (reviewed.some(({status}) => status === "reviewed")) {
            added = true;
            break;
          }
          if (!reviewed.length || reviewed.every(({status}) => ["Sol unavailable", "Sol timed out", "transport error"].includes(status))) break;
        }
        if (!added) continue;
      }
      await chain("append", candidate.target);
      await report({position: Number(current.position) + 1, resource: candidate.target});
      added = true;
      break;
    }
    if (!added) {
      const pending = JSON.parse(await chain("candidates")).candidates
        .filter(candidate => !candidate.review_note && candidate.ready_at > Date.now() / 1000);
      if (pending.length) {
        return {stop: "publisher retry pending", retryAt: Math.min(...pending.map(candidate => candidate.ready_at)), outcomes};
      }
      const branch = JSON.parse(await chain("backtrack"));
      if (!branch.backtracked) return {stop: "available technical branches exhausted", outcomes};
      await report({backtrackedTo: branch.position, branch: branch.branch});
    }
  }
})
