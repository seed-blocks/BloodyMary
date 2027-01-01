// node --test worker/
import assert from "node:assert/strict";
import test from "node:test";
import worker from "./index.js";

const film = "0123456789", date = "Fri, 01 Jan 2027 08:00:00 GMT";
const ask = (headers, stored = { etag: '"new"', "last-modified": date }) =>
  worker.fetch(new Request("https://bloodymary.dev/film.mp4", { headers: { range: "bytes=2-4", ...headers } }), {
    ASSETS: { fetch: async (r) => (r.headers.get("if-none-match") === stored.etag ? new Response(null, { status: 304 }) : new Response(film, { headers: stored })) },
  });
const part = async (response) => {
  assert.equal(response.status, 206);
  assert.equal(response.headers.get("content-range"), "bytes 2-4/10");
  assert.equal(await response.text(), "234");
};
const whole = async (response) => {
  assert.equal(response.status, 200);
  assert.equal(response.headers.get("content-range"), null);
  assert.equal(await response.text(), film);
};

test("a range without a condition gets its part", async () => part(await ask({})));
test("a matching tag or date gets its part", async () => {
  await part(await ask({ "if-range": '"new"' }));
  await part(await ask({ "if-range": date }));
});
test("a stale tag or date gets the whole new film", async () => {
  await whole(await ask({ "if-range": '"old"' }));
  await whole(await ask({ "if-range": "Thu, 31 Dec 2026 08:00:00 GMT" }));
});
test("a weak tag never vouches for a part", async () => whole(await ask({ "if-range": 'W/"new"' }, { etag: 'W/"new"' })));
test("a file without tag and date gets sent whole when there is a condition", async () => whole(await ask({ "if-range": '"new"' }, {})));
test("a film that the browser still has is not sent again", async () => assert.equal((await ask({ "if-none-match": '"new"' })).status, 304));
