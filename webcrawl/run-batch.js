// Execute from the Codex tool loop after loading this function.
// Each curl command uses only the approved direct HTTP transport.
(async function runWebBatch(tools, database, count = 10, focus = []) {
  const quote = (value) => "'" + String(value).replace(/'/g, "'\\''") + "'";
  const execute = async (parts) => {
    const cmd = parts[0] === "curl"
      ? "curl -L --fail " + parts.slice(3).map(quote).join(" ")
      : parts.map(quote).join(" ");
    let result = await tools.exec_command({cmd, max_output_tokens: 5000});
    let output = result.output;
    while (result.session_id) {
      result = await tools.write_stdin({
        session_id: result.session_id, chars: "", yield_time_ms: 1000, max_output_tokens: 5000,
      });
      output += result.output;
    }
    return {...result, output};
  };
  const verb = ["python3", "webcrawl/extract.py", "--db", database];
  const queue = await execute([
    ...verb, "pending", "--count", count, "--spread-hosts", ...focus.flatMap(url => ["--focus", url]),
  ]);
  if (queue.exit_code !== 0) throw new Error(queue.output);
  const urls = JSON.parse(queue.output);
  if (!urls.length) return [];
  const location = "from pathlib import Path; root=Path.cwd()/'.jj'; print(root if root.is_dir() and not root.is_symlink() else '/tmp')";
  const cache = await execute(["python3", "-B", "-c", location]);
  if (cache.exit_code !== 0) throw new Error(cache.output);
  const temporary = await execute(["mktemp", "-d", cache.output.trim() + "/inkling-citations.XXXXXX"]);
  if (temporary.exit_code !== 0) throw new Error(temporary.output);
  const directory = temporary.output.trim();
  const transport = [
    "curl", "-L", "--fail", "-sS", "--globoff", "--noproxy", "*", "--proto", "=http,https",
    "--proto-redir", "=http,https", "--max-redirs", "0", "--no-netrc",
    "--disallow-username-in-url", "--header", "Authorization:", "--header", "Cookie:",
    "--max-time", "15",
  ];
  const userAgent = "InklingResearchBot/1.0 (https://github.com/antstanley/inkling-research-graph)";
  const config = await execute(["python3", "webcrawl/public_fetch.py", "--check-config"]);
  if (config.exit_code !== 0) throw new Error(config.output);
  const dns = new Map();
  const transportRetryAt = () => Date.now() / 1000 + 120;
  const resolve = async ({ host, port, label, url }) => {
    const key = host + ":" + port;
    if (!dns.has(key)) {
      dns.set(key, (async () => {
        const responses = await Promise.all(["A", "AAAA"].map((type) => execute([
          ...transport, "--resolve", "dns.google:443:8.8.8.8", "--",
          "https://dns.google/resolve?name=" + label + "&type=" + type,
        ])));
        if (responses.some((response) => response.exit_code !== 0)) {
          return { error: "Public DNS lookup failed", deferred_until: transportRetryAt() };
        }
        const pin = await execute([
          "python3", "webcrawl/public_fetch.py", url, "--answers",
          ...responses.map((response) => response.output),
        ]);
        return pin.exit_code === 0
          ? { pin: pin.output.trim() }
          : pin.output.includes("Nonpublic IP address")
            ? { error: "Publisher DNS returned a nonpublic address", blocked: true }
            : { error: pin.output.trim() };
      })());
    }
    return dns.get(key);
  };
  const retrieve = async (url, body, redirects) => {
    let current = url;
    for (let hop = 0; hop <= 6; hop += 1) {
      const validation = await execute(["python3", "webcrawl/public_fetch.py", current]);
      if (validation.exit_code !== 0) {
        return { exitcode: 2, blocked: true, errormsg: validation.output.trim(), redirects };
      }
      const destination = JSON.parse(validation.output);
      if (hop > 0) {
        const cooldown = await execute([...verb, "host-cooldown", destination.host]);
        if (cooldown.exit_code !== 0) throw new Error("Host cooldown unavailable");
        const deferred_until = Number(cooldown.output.trim());
        if (deferred_until > Date.now() / 1000) {
          return {
            exitcode: 1, deferred_until, redirects, url_effective: destination.url,
            errormsg: "Redirect destination is in publisher cooldown",
          };
        }
      }
      const resolved = await resolve(destination);
      if (!resolved.pin) {
        return {
          exitcode: 6, blocked: resolved.blocked, errormsg: resolved.error, redirects,
          url_effective: destination.url, deferred_until: resolved.deferred_until,
        };
      }
      const writeOut = "%{http_code}\\n%{exitcode}\\n%{content_type}\\n%{redirect_url}\\n%{errormsg}\\n%header{retry-after}\\n";
      const response = await execute([
        ...transport, "--resolve", resolved.pin, "--max-filesize", "2500000",
        "--user-agent", userAgent, "-o", body, "-w", writeOut, "--", destination.url,
      ]);
      const lines = response.output.split("\n");
      const start = lines.findIndex((line) => /^\d{3}$/.test(line));
      if (start < 0 || !/^\d+$/.test(lines[start + 1] || "")) {
        return {
          exitcode: response.exit_code || 1, errormsg: "Transport metadata unavailable", redirects,
          url_effective: destination.url, deferred_until: transportRetryAt(),
        };
      }
      const http_code = Number(lines[start]);
      const exitcode = Number(lines[start + 1]);
      const [content_type, redirect_url, errormsg, retryHeader] = lines.slice(start + 2, start + 6);
      const url_effective = destination.url;
      const retry_after = /^\d+$/.test(retryHeader || "")
        ? Number(retryHeader)
        : Math.max(0, Math.ceil((Date.parse(retryHeader) - Date.now()) / 1000));
      if (http_code >= 300 && http_code < 400 && redirect_url) {
        const next = await execute(["python3", "webcrawl/public_fetch.py", redirect_url]);
        if (next.exit_code !== 0) {
          let blocked_redirect_host = "";
          try {
            blocked_redirect_host = new URL(redirect_url).hostname;
          } catch {
            // The referral was malformed and has no hostname to retain.
          }
          return {
            exitcode: 2, blocked: true, http_code, blocked_redirect_host, redirects,
            url_effective, errormsg: next.output.trim() || "Redirect destination is disallowed",
          };
        }
        current = JSON.parse(next.output).url;
        redirects.push({ source: destination.url, target: current, status: http_code });
        continue;
      }
      return { url_effective, content_type, http_code, exitcode, errormsg, retry_after, redirects };
    }
    return { exitcode: 47, blocked: true, errormsg: "Redirect limit reached", redirects };
  };

  const fetched = await Promise.all(urls.map(async (url, index) => {
    const body = directory + "/" + index;
    const redirects = [];
    try {
      return { url, body, metadata: await retrieve(url, body, redirects) };
    } catch {
      return { url, body, metadata: {
        exitcode: 1, errormsg: "Transport response could not be decoded", redirects,
        url_effective: redirects.at(-1)?.target || url, deferred_until: transportRetryAt(),
      } };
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
