// node --test worker/
import assert from "node:assert/strict";
import test from "node:test";
import worker from "./index.js";

const demo = "0123456789", date = "Fri, 01 Jan 2027 08:00:00 GMT";
const ask = (headers, stored = { etag: '"new"', "last-modified": date }) =>
  worker.fetch(new Request("https://bloodymary.dev/demo.mp4", { headers: { range: "bytes=2-4", ...headers } }), {
    ASSETS: { fetch: async (r) => (r.headers.get("if-none-match") === stored.etag ? new Response(null, { status: 304 }) : new Response(demo, { headers: stored })) },
  });
const part = async (response) => {
  assert.equal(response.status, 206);
  assert.equal(response.headers.get("content-range"), "bytes 2-4/10");
  assert.equal(await response.text(), "234");
};
const whole = async (response) => {
  assert.equal(response.status, 200);
  assert.equal(response.headers.get("content-range"), null);
  assert.equal(await response.text(), demo);
};

test("a range without a condition gets its part", async () => part(await ask({})));
test("a matching tag or date gets its part", async () => {
  await part(await ask({ "if-range": '"new"' }));
  await part(await ask({ "if-range": date }));
});
test("a stale tag or date gets the whole new video", async () => {
  await whole(await ask({ "if-range": '"old"' }));
  await whole(await ask({ "if-range": "Thu, 31 Dec 2026 08:00:00 GMT" }));
});
test("a weak tag never vouches for a part", async () => whole(await ask({ "if-range": 'W/"new"' }, { etag: 'W/"new"' })));
test("a file without tag and date gets sent whole when there is a condition", async () => whole(await ask({ "if-range": '"new"' }, {})));
test("a video that the browser still has is not sent again", async () => assert.equal((await ask({ "if-none-match": '"new"' })).status, 304));

const stored = { "/docs/": "home", "/docs/camera/": "page", "/docs.md": "# Home", "/docs/camera.md": "# Camera", "/docs/recipes/dog.md": "# Dog", "/docs/index.json": "{}" };
const read = async (path, accept, method = "GET") => {
  const answer = await worker.fetch(new Request(`https://bloodymary.dev${path}`, { method, headers: accept ? { accept } : {} }), {
    ASSETS: { fetch: async (r) => {
      const at = new URL(r.url).pathname, body = stored[at];
      return new Response(r.method === "HEAD" ? null : body ?? "lost", { status: body ? 200 : 404, headers: { "content-type": at.endsWith(".md") ? "text/markdown" : "text/html" } });
    } },
  });
  return [answer.status, await answer.text(), answer.headers.get("vary")];
};
test("a page of the documentation is Markdown for whoever asks for it, with or without its last slash", async () => {
  assert.deepEqual(await read("/docs/camera/", "text/markdown"), [200, "# Camera", "Accept"]);
  assert.deepEqual(await read("/docs/camera", "text/markdown, text/html;q=0.9, */*;q=0.1"), [200, "# Camera", "Accept"]);
  assert.deepEqual(await read("/docs/recipes/dog/", "text/markdown"), [200, "# Dog", "Accept"]);
  assert.deepEqual(await read("/docs/", "text/markdown"), [200, "# Home", "Accept"]);
  assert.deepEqual(await read("/docs/camera/", "text/markdown", "HEAD"), [200, "", "Accept"]);
});
test("browsers and programs that take anything get the page, and caches learn that it depends", async () => {
  for (const accept of [null, "*/*", "text/html,application/xhtml+xml,*/*;q=0.8", "text/html, text/markdown;q=0.5", "text/markdown;q=0"]) {
    assert.deepEqual(await read("/docs/camera/", accept), [200, "page", "Accept"], accept);
  }
});
test("files of the documentation and pages that are not there stay as they are", async () => {
  assert.deepEqual(await read("/docs/index.json", "text/markdown"), [200, "{}", null]);
  assert.deepEqual(await read("/docs/camera.md", null), [200, "# Camera", null]);
  assert.deepEqual(await read("/docs/nothing/", "text/markdown"), [404, "lost", "Accept"]);
});
test("a range counts for the kinds that it covers, and the most specific one decides", async () => {
  for (const [accept, body] of [
    ["text/markdown;q=0.2, text/*;q=0.9", "page"],
    ["text/markdown;q=0.5, */*;q=0.8", "page"],
    ["text/markdown;q=0.9, text/*;q=0.5", "# Camera"],
    ["text/markdown;q=0.8, text/html;q=0.8", "# Camera"],
    ["text/markdown, text/html;q=0, */*", "# Camera"],
    ["text/markdown;q=0.5, text/html;q=0.1, text/*;q=0.9", "# Camera"],
    ["text/*", "page"],
  ]) assert.equal((await read("/docs/camera/", accept))[1], body, accept);
});
