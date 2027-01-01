// Serves out/site as bloodymary.dev does, with worker/index.js and _headers, to look at it and to test it: node site/serve.mjs [PORT]
import { createHash } from "node:crypto";
import { readFile, stat } from "node:fs/promises";
import { createServer } from "node:http";
import { extname, join } from "node:path";
import { fileURLToPath } from "node:url";
import worker from "../worker/index.js";

const root = fileURLToPath(new URL("../out/site", import.meta.url));
const types = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".svg": "image/svg+xml", ".webp": "image/webp", ".png": "image/png", ".ico": "image/x-icon", ".woff2": "font/woff2", ".mp4": "video/mp4", ".txt": "text/plain", ".md": "text/markdown", ".xml": "application/xml", ".vtt": "text/vtt" };

async function headerRules() { // read for each answer, since every build writes other hashes
  const rules = [];
  for (const line of (await readFile(join(root, "_headers"), "utf8")).split("\n")) {
    if (/^\//.test(line)) rules.push({ pattern: line.includes("*"), match: new RegExp(`^${line.trim().split("*").map((s) => s.replace(/[.+?^${}()|[\]\\]/g, "\\$&")).join("(.*)")}$`), lines: [] });
    else if (/^\s+\S/.test(line)) rules.at(-1).lines.push(line.trim());
  }
  return rules;
}

const ASSETS = {
  async fetch(request) {
    const path = decodeURIComponent(new URL(request.url).pathname);
    let file = join(root, path), status = 200;
    const kind = await stat(file).catch(() => null);
    if (kind?.isDirectory()) {
      if (!path.endsWith("/")) return new Response(null, { status: 307, headers: { location: `${path}/` } });
      file = join(file, "index.html");
    }
    let body = await readFile(file).catch(() => null);
    if (!body) [body, status, file] = [await readFile(join(root, "404.html")), 404, "404.html"];
    const headers = new Headers({ "content-type": types[extname(file)] ?? "application/octet-stream", etag: `"${createHash("sha1").update(body).digest("hex")}"` });
    const given = new Set(); // as Cloudflare does it: exact addresses before patterns, and a second rule adds its line to that of the first unless "! Name" has taken that away
    for (const { match, lines } of (await headerRules()).sort((a, b) => a.pattern - b.pattern)) {
      const splat = match.exec(path)?.[1] ?? "";
      if (!match.test(path)) continue;
      for (const line of lines.filter((l) => l.startsWith("! "))) { headers.delete(line.slice(2)); given.delete(line.slice(2).toLowerCase()); }
      const mine = [];
      for (const line of lines.filter((l) => !l.startsWith("! "))) {
        const name = line.slice(0, line.indexOf(":")).toLowerCase(), value = line.slice(line.indexOf(":") + 1).trim().replaceAll(":splat", splat);
        given.has(name) ? headers.append(name, value) : headers.set(name, value);
        mine.push(name);
      }
      mine.forEach((name) => given.add(name));
    }
    return new Response(request.method === "HEAD" ? null : body, { status, headers });
  },
};

const port = Number(process.argv[2] ?? 4321);
createServer(async (q, s) => {
  const answer = await worker.fetch(new Request(`https://bloodymary.dev${q.url}`, { method: q.method, headers: q.headers }), { ASSETS });
  s.writeHead(answer.status, Object.fromEntries(answer.headers));
  s.end(Buffer.from(await answer.arrayBuffer()));
}).listen(port, "127.0.0.1", () => console.log(`http://127.0.0.1:${port}`));
