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

    const whole = await env.ASSETS.fetch(url.href);
    if (whole.status !== 200) return whole;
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
