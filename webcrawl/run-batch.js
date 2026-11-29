// Execute from the Codex tool loop after loading this function.
// Each curl command uses only the approved direct HTTP transport.
(async function runWebBatch(tools, database, count = 10, focus = []) {
  const quote = (value) => "'" + String(value).replace(/'/g, "'\\''") + "'";
  const execute = async (parts) => tools.exec_command({
    cmd: parts[0] === "curl"
      ? "curl -L --fail " + parts.slice(3).map(quote).join(" ")
      : parts.map(quote).join(" "),
    max_output_tokens: 5000,
  });
  const verb = ["python3", "webcrawl/extract.py", "--db", database];
  const queue = await execute([...verb, "pending", "--count", count, ...focus.flatMap(url => ["--focus", url])]);
  if (queue.exit_code !== 0) throw new Error(queue.output);
  const urls = JSON.parse(queue.output);
  const temporary = await execute(["mktemp", "-d", "/tmp/inkling-citations.XXXXXX"]);
  if (temporary.exit_code !== 0) throw new Error(temporary.output);
  const directory = temporary.output.trim();
  const transport = [
    "curl", "-L", "--fail", "-sS", "--noproxy", "*", "--proto", "=http,https",
    "--proto-redir", "=http,https", "--max-redirs", "0", "--no-netrc",
    "--disallow-username-in-url", "--header", "Authorization:", "--header", "Cookie:",
    "--max-time", "15",
  ];
  const config = await execute(["python3", "webcrawl/public_fetch.py", "--check-config"]);
  if (config.exit_code !== 0) throw new Error(config.output);
  const dns = new Map();
  const resolve = async ({ host, port, label, url }) => {
    const key = host + ":" + port;
    if (!dns.has(key)) {
      dns.set(key, (async () => {
        const responses = await Promise.all(["A", "AAAA"].map((type) => execute([
          ...transport, "--resolve", "dns.google:443:8.8.8.8", "--",
          "https://dns.google/resolve?name=" + label + "&type=" + type,
        ])));
        if (responses.some((response) => response.exit_code !== 0)) {
          return { error: "Public DNS lookup failed" };
        }
        const pin = await execute([
          "python3", "webcrawl/public_fetch.py", url, "--answers",
          ...responses.map((response) => response.output),
        ]);
        return pin.exit_code === 0
          ? { pin: pin.output.trim() }
          : { error: pin.output.trim(), blocked: pin.output.includes("Nonpublic IP address") };
      })());
    }
    return dns.get(key);
  };
  const retrieve = async (url, body) => {
    let current = url;
    const redirects = [];
    for (let hop = 0; hop <= 6; hop += 1) {
      const validation = await execute(["python3", "webcrawl/public_fetch.py", current]);
      if (validation.exit_code !== 0) {
        return { exitcode: 2, blocked: true, errormsg: validation.output.trim(), redirects };
      }
      const destination = JSON.parse(validation.output);
      const resolved = await resolve(destination);
      if (!resolved.pin) {
        return { exitcode: 6, blocked: resolved.blocked, errormsg: resolved.error, redirects };
      }
      const writeOut = "%{http_code}\\n%{exitcode}\\n%{content_type}\\n%{redirect_url}\\n%{errormsg}\\n";
      const response = await execute([
        ...transport, "--resolve", resolved.pin, "--max-filesize", "2500000",
        "-o", body, "-w", writeOut, "--", destination.url,
      ]);
      const lines = response.output.split("\n");
      const start = lines.findIndex((line) => /^\d{3}$/.test(line));
      if (start < 0 || !/^\d+$/.test(lines[start + 1] || "")) {
        return { exitcode: response.exit_code || 1, errormsg: "Transport metadata unavailable", redirects };
      }
      const http_code = Number(lines[start]);
      const exitcode = Number(lines[start + 1]);
      const [content_type, redirect_url, errormsg] = lines.slice(start + 2, start + 5);
      const url_effective = destination.url;
      if (http_code >= 300 && http_code < 400 && redirect_url) {
        const next = await execute(["python3", "webcrawl/public_fetch.py", redirect_url]);
        if (next.exit_code !== 0) {
          return { exitcode: 2, blocked: true, http_code, errormsg: "Redirect destination is disallowed", redirects };
        }
        current = JSON.parse(next.output).url;
        redirects.push({ source: destination.url, target: current, status: http_code });
        continue;
      }
      return { url_effective, content_type, http_code, exitcode, errormsg, redirects };
    }
    return { exitcode: 47, blocked: true, errormsg: "Redirect limit reached", redirects };
  };

  const fetched = await Promise.all(urls.map(async (url, index) => {
    const body = directory + "/" + index;
    try {
      return { url, body, metadata: await retrieve(url, body) };
    } catch {
      return { url, body, metadata: { exitcode: 1, errormsg: "Transport response could not be decoded" } };
    }
  }));
  const results = [];
  for (const { url, body, metadata } of fetched) {
    const ingestion = await execute([...verb, "ingest", url, body, JSON.stringify(metadata)]);
    if (ingestion.exit_code !== 0) throw new Error(ingestion.output);
    results.push([url, metadata.http_code || 0, metadata.errormsg || ""]);
  }
  return results;
})
