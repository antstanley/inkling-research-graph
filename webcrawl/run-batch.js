// Execute from the Codex tool loop after loading this function.
// Each curl command uses only the approved direct HTTP transport.
(async function runWebBatch(tools, database, count = 10) {
  const quote = (value) => "'" + String(value).replace(/'/g, "'\\''") + "'";
  const execute = async (parts) => tools.exec_command({
    cmd: parts[0] === "curl"
      ? "curl -L --fail " + parts.slice(3).map(quote).join(" ")
      : parts.map(quote).join(" "),
    max_output_tokens: 2500,
  });
  const verb = ["python3", "webcrawl/extract.py", "--db", database];
  const queue = await execute([...verb, "pending", "--count", count]);
  if (queue.exit_code !== 0) throw new Error(queue.output);
  const urls = JSON.parse(queue.output);
  const temporary = await execute(["mktemp", "-d", "/tmp/inkling-citations.XXXXXX"]);
  if (temporary.exit_code !== 0) throw new Error(temporary.output);
  const directory = temporary.output.trim();
  const transport = [
    "curl", "-L", "--fail", "-sS", "--noproxy", "*", "--proto", "=https",
    "--proto-redir", "=https", "--max-redirs", "0", "--no-netrc",
    "--disallow-username-in-url", "--header", "Authorization:", "--header", "Cookie:",
    "--max-time", "15",
  ];
  const config = await execute(["python3", "webcrawl/public_fetch.py", "--check-config"]);
  if (config.exit_code !== 0) throw new Error(config.output);
  const dns = new Map();
  const resolve = async ({ host, label, url }) => {
    if (!dns.has(host)) {
      dns.set(host, (async () => {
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
    return dns.get(host);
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
      const response = await execute([
        ...transport, "--resolve", resolved.pin, "--max-filesize", "2500000",
        "-o", body, "-w", "%{json}\n", "--", destination.url,
      ]);
      const metadataLine = response.output.split("\n").find((line) => line.startsWith("{"));
      if (!metadataLine) {
        return { exitcode: response.exit_code || 1, errormsg: response.output.trim(), redirects };
      }
      const { url_effective, content_type, http_code, exitcode, errormsg, redirect_url } =
        JSON.parse(metadataLine);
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
    const metadata = await retrieve(url, body);
    return { url, body, metadata };
  }));
  const results = [];
  for (const { url, body, metadata } of fetched) {
    const ingestion = await execute([...verb, "ingest", url, body, JSON.stringify(metadata)]);
    if (ingestion.exit_code !== 0) throw new Error(ingestion.output);
    results.push([url, metadata.http_code || 0, metadata.errormsg || ""]);
  }
  return results;
})
