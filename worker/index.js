// Serves bloodymary.dev from the static files. It adds three things that those lack: https for everyone,
// parts of a video, without which Safari plays none, and the documentation as Markdown for whoever asks for that.
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.protocol === "http:") {
      url.protocol = "https:";
      return Response.redirect(url.href, 301);
    }
    const twin = markdown(url.pathname);
    if (twin) return page(request, env, url, twin);
    const isVideo = /\.(mp4|webm)$/.test(url.pathname);
    const range = isVideo && request.method === "GET" && /^bytes=(\d*)-(\d*)$/.exec(request.headers.get("range") ?? "");
    if (!range || (range[1] === "" && range[2] === "")) return env.ASSETS.fetch(request);

    const plain = new Headers(request.headers); // the conditions stay: an unchanged film is a 304, with or without a range
    plain.delete("range");
    plain.delete("if-range");
    const whole = await env.ASSETS.fetch(new Request(url.href, { headers: plain }));
    if (whole.status !== 200 || !unchanged(request.headers.get("if-range"), whole.headers)) return whole;
    const bytes = await whole.arrayBuffer();
    const size = bytes.byteLength;
    const start = range[1] === "" ? Math.max(0, size - Number(range[2])) : Number(range[1]);
    const end = range[1] === "" || range[2] === "" ? size - 1 : Math.min(size - 1, Number(range[2]));
    const headers = new Headers(whole.headers);
    headers.set("accept-ranges", "bytes");
    headers.delete("content-length");
    if (start > end) {
      headers.set("content-range", `bytes */${size}`);
      return new Response(null, { status: 416, headers });
    }
    headers.set("content-range", `bytes ${start}-${end}/${size}`);
    return new Response(bytes.slice(start, end + 1), { status: 206, headers });
  },
};

/** Whether the parts that a browser has are of this file (RFC 9110, 13.1.5): no condition, or the same strong tag or date to the letter. */
function unchanged(condition, headers) {
  if (condition === null) return true;
  return !condition.startsWith("W/") && (condition === headers.get("etag") || condition === headers.get("last-modified"));
}

/** The Markdown beside a page of the documentation: /docs/camera/ has /docs/camera.md. Nothing for files. */
function markdown(path) {
  const page = /^(\/docs(?:\/[\w-]+)*)\/?$/.exec(path);
  return page && `${page[1]}.md`;
}

/** A page of the documentation, as HTML or as Markdown. Both say that the answer depends on `Accept`. */
async function page(request, env, url, twin) {
  const asked = new Request(new URL(twin, url), request);
  const found = prefersMarkdown(request.headers.get("accept")) ? await env.ASSETS.fetch(asked) : null;
  const answer = found && found.status !== 404 ? found : await env.ASSETS.fetch(request);
  const headers = new Headers(answer.headers);
  headers.append("vary", "Accept");
  return new Response(answer.body, { status: answer.status, statusText: answer.statusText, headers });
}

/** Whether `Accept` names text/markdown and gives it no less than HTML gets. Each kind has the quality of the most specific range that covers it (RFC 9110, 12.5.1). */
function prefersMarkdown(accept) {
  const ranges = new Map((accept ?? "").toLowerCase().split(",").map((part) => {
    const [type, ...rest] = part.split(";").map((s) => s.trim());
    const q = rest.find((r) => r.startsWith("q="));
    return [type, q ? Number(q.slice(2)) || 0 : 1];
  }));
  const quality = (kind) => ranges.get(kind) ?? ranges.get("text/*") ?? ranges.get("*/*") ?? 0;
  return ranges.has("text/markdown") && quality("text/markdown") > 0 && quality("text/markdown") >= quality("text/html");
}
