// Serves bloodymary.dev from the static files. It adds two things that those lack: https for everyone,
// and parts of a video, without which Safari plays none.
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.protocol === "http:") {
      url.protocol = "https:";
      return Response.redirect(url.href, 301);
    }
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
