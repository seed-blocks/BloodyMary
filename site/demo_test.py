# /// script
# requires-python = ">=3.10"
# dependencies = ["playwright"]
# ///
"""The player of src/scripts/demo.js in YouTube mode, against a stand-in for YouTube: uv run site/demo_test.py

Needs the Chromium and WebKit of Playwright. It loads nothing from a network and needs no built site. `DEMO_JS` names another copy of the script."""

import os
import pathlib
import unittest

from playwright.sync_api import sync_playwright

SCRIPT = pathlib.Path(os.environ.get("DEMO_JS", pathlib.Path(__file__).parent / "src/scripts/demo.js")).read_text()
PAGE = """<!doctype html><section class="act"><div class="screen"><a class="reel" href="https://www.youtube.com/watch?v=ours" data-demo="ours">Play</a>
<div class="player" hidden></div><div class="after" hidden><h3 tabindex="-1">Who</h3><a class="next" href="https://www.youtube.com/watch?v=vois" data-demo="vois">Vois</a><button class="again">Again</button></div></div></section>
<button id="elsewhere">Other act</button><script>window.counted = []; document.addEventListener("count", (e) => counted.push(e.detail));</script><script type="module" src="/demo.js"></script>"""
# Each player waits in `players` until the test makes YouTube speak
YOUTUBE = """window.players = []; window.YT = { PlayerState: { ENDED: 0, PLAYING: 1, BUFFERING: 3 }, Player: class {
  constructor(place, options) { this.on = options.events; this.id = options.videoId; this.played = 0; this.frame = document.createElement("iframe"); place.replaceWith(this.frame); players.push(this); }
  ready() { this.on.onReady({ target: this }); } state(data) { this.on.onStateChange({ data, target: this }); }
  playVideo() { this.played++; } pauseVideo() {} getIframe() { return this.frame; } getDuration() { return 100; } getCurrentTime() { return 1; } destroy() { this.frame.remove(); } } };
onYouTubeIframeAPIReady();"""
SHOWN = "['.reel', '.player', '.after'].filter((s) => !document.querySelector(s).hidden).join()"


class Player(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.playwright = sync_playwright().start()
        cls.addClassCleanup(cls.playwright.stop)
        cls.browsers = [getattr(cls.playwright, name).launch() for name in ("chromium", "webkit")]
        for browser in cls.browsers:
            cls.addClassCleanup(browser.close)

    def pages(self, api=YOUTUBE):
        """A fresh page in each browser."""
        def answer(route):
            path = route.request.url.rsplit("/", 1)[1]
            kind, body = {"demo.js": ("text/javascript", SCRIPT), "iframe_api": ("text/javascript", api)}.get(path, ("text/html", PAGE))
            route.fulfill(content_type=kind, body=body)

        for browser in self.browsers:
            page = browser.new_page()
            self.addCleanup(page.close)
            page.route("**/*", answer)
            page.clock.install()
            page.goto("https://demo.test/")
            yield page

    def test_silence_brings_the_link(self):
        for api in (YOUTUBE, "/* its second script is blocked */"):
            for page in self.pages(api):
                page.click(".reel")
                page.wait_for_timeout(100)
                page.clock.run_for(30000)
                link = page.locator(".player > a")
                self.assertEqual(link.count(), 1)
                self.assertEqual(link.get_attribute("href"), "https://www.youtube.com/watch?v=ours")
                if api == YOUTUBE:  # and a late answer changes nothing
                    page.evaluate("players[0].ready()")
                    self.assertEqual([link.count(), page.evaluate("players[0].played")], [1, 0])

    def test_leaving_cancels(self):
        for page in self.pages():
            page.click(".reel")
            page.wait_for_function("window.players?.length === 1")
            page.focus("#elsewhere")
            page.evaluate("document.querySelector('.act').dispatchEvent(new Event('leave'))")
            page.evaluate("players[0].ready()")
            self.assertEqual(page.evaluate("[players[0].played, document.activeElement.id]"), [0, "elsewhere"])
            self.assertEqual(page.evaluate(SHOWN), ".reel")
            page.click(".reel")  # and it can be asked again
            page.evaluate("players[1].ready()")
            self.assertEqual(page.evaluate("players[1].played"), 1)
            page.clock.run_for(30000)
            self.assertEqual(page.locator(".player > iframe").count(), 1)

    def test_counts_what_plays(self):
        for page in self.pages():
            page.click(".reel")
            page.wait_for_function("window.players?.length === 1")
            page.evaluate("players[0].ready(); players[0].state(3)")
            self.assertEqual(page.evaluate("counted"), [])
            page.evaluate("players[0].state(1); players[0].state(3); players[0].state(1)")
            self.assertEqual(page.evaluate("counted"), ["demo_play"])
            page.evaluate("players[0].state(0)")
            self.assertEqual([page.evaluate("counted"), page.evaluate(SHOWN)], [["demo_play", "demo_end"], ".after"])


if __name__ == "__main__":
    unittest.main()
