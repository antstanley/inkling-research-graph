// Run a Sol review batch through the Codex tool loop.
(async function runWebReadBatch(tools, database, count = 6, fullBody = false, focus = []) {
  const quote = (value) => "'" + String(value).replace(/'/g, "'\\''") + "'";
  const runCommand = async (parts, options = {}) => {
    let result = await tools.exec_command({cmd: parts.map(quote).join(" "), ...options});
    let output = result.output;
    while (result.session_id) {
      result = await tools.write_stdin({
        session_id: result.session_id, chars: "", yield_time_ms: 1000,
        max_output_tokens: options.max_output_tokens,
      });
      output += result.output;
    }
    return {...result, output};
  };
  const reader = ["python3", "-B", "webcrawl/read.py", "--db", database];
  const location = "from pathlib import Path; root=Path.cwd()/'.jj'; print(root if root.is_dir() and not root.is_symlink() else '/tmp')";
  const scratch = await runCommand(["python3", "-B", "-c", location]);
  if (scratch.exit_code !== 0) throw new Error(scratch.output);
  const manifest = await runCommand(["mktemp", scratch.output.trim() + "/inkling-review-list.XXXXXX"]);
  if (manifest.exit_code !== 0) throw new Error(manifest.output);
  const list = manifest.output.trim();
  const stage = await runCommand([...reader, "--count", count, "--manifest", list, ...(fullBody ? ["--full-body"] : []), ...focus.flatMap(url => ["--focus", url])]);
  if (stage.exit_code !== 0) throw new Error(stage.output);
  const jobCount = Number(stage.output.trim());
  const readManifest = "import json, sys; print(json.dumps(json.load(open(sys.argv[1]))[int(sys.argv[2])], ensure_ascii=False))";
  const fetched = await Promise.allSettled(Array.from({length: jobCount}, async (_, index) => {
    const result = await runCommand(["python3", "-c", readManifest, list, index],
      {max_output_tokens: 18000});
    if (result.exit_code !== 0) throw new Error(result.output);
    return JSON.parse(result.output);
  }));
  const jobs = fetched.filter((result) => result.status === "fulfilled").map((result) => result.value);
  const setOutput = "from pathlib import Path; import sys; Path(sys.argv[1]).write_text(sys.argv[2])";
  const collect = async (directory, stdout) => {
    const lines = stdout.split("\n").filter((line) => line.startsWith("{")).join("\n");
    const written = await runCommand(["python3", "-c", setOutput, directory + "/output.jsonl", lines]);
    if (written.exit_code !== 0) {
      return {status: "output unavailable", directory};
    }
    const collected = await runCommand([...reader, "--collect", directory]);
    return {
      status: collected.output.startsWith("Partial review:") ? "partial review"
        : collected.exit_code === 0 && collected.output.startsWith("notes/web/sol/") ? "reviewed" : "invalid response",
      output: collected.output.trim(),
    };
  };
  let collecting = Promise.resolve();
  const outcomes = await Promise.allSettled(jobs.map(async ({directory, command}) => {
    const deadline = Date.now() + 180_000;
    let result = await tools.exec_command({
      cmd: command, tty: true, yield_time_ms: 1000, max_output_tokens: 4500,
    });
    let stdout = result.output;
    while (result.session_id) {
      if (Date.now() > deadline) {
        await tools.write_stdin({session_id: result.session_id, chars: "\u0003", max_output_tokens: 100});
        return {status: "Sol timed out", directory};
      }
      result = await tools.write_stdin({
        session_id: result.session_id, chars: "", yield_time_ms: 1000, max_output_tokens: 4500,
      });
      stdout += result.output;
    }
    if (result.exit_code !== 0) {
      return {status: "Sol unavailable", directory};
    }
    // Commit completed responses while slower jobs in this batch are still running.
    const saved = collecting.then(() => collect(directory, stdout));
    collecting = saved.catch(() => {});
    return saved;
  }));
  return outcomes.map((item) => item.status === "fulfilled" ? item.value : {status: "transport error"});
})
