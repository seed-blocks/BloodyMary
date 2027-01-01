#!/bin/sh
# Looks at the site as a browser gets it, before and after each deploy. Ends with 1 when a page would be white or broken:
#
#   npx wrangler dev --port 8799 --upstream-protocol https     then, beside it
#   site/check.sh http://127.0.0.1:8799
#   site/check.sh https://bloodymary.dev
#
# Only Cloudflare's own handling of _headers counts, so never check site/serve.mjs with it. Needs uv and the Chromium of Playwright.
set -eu
[ $# = 1 ] || { echo "usage: site/check.sh ADDRESS" >&2; exit 2; }
exec uv run -q --with playwright python - "${1%/}" <<'PY'
import base64
import hashlib
import re
import sys
import urllib.error
import urllib.request

from playwright.sync_api import sync_playwright

ADDRESS = sys.argv[1]
PAGES = {"/": 200, "/capabilities/": 200, "/docs/": 200, "/docs/licence/": 200, "/nothing-stands-here/": 404}

# As much of YouTube's library as makes a player. The policy of the page is asked for it and for its frame
YOUTUBE = """window.YT = { PlayerState: {}, Player: class { constructor(place, { videoId, host }) { const f = document.createElement("iframe"); f.src = `${host}/embed/${videoId}`; place.replaceWith(f); } destroy() {} } }; onYouTubeIframeAPIReady();"""


def get(path):
    """The status, every header line and the text, as they come over the wire."""
    request = urllib.request.Request(ADDRESS + path, headers={"accept": "text/html", "user-agent": "Mozilla/5.0 (bloodymary.dev site/check.sh)"})
    try:
        answer = urllib.request.urlopen(request, timeout=30)
    except urllib.error.HTTPError as error:
        answer = error
    with answer:
        return answer.status, answer.headers, answer.read().decode()


def headers(path, wanted):
    """What is wrong with the policy of a page."""
    status, lines, text = get(path)
    if status != wanted:
        yield f"status {status}, not {wanted}"
    policies = [p for line in lines.get_all("content-security-policy") or [] for p in line.split(",")]  # a comma parts two policies in one line
    if len(policies) != 1:
        yield f"{len(policies)} security policies: a browser obeys all of them at once"
    for policy in policies:
        rules = {rule.split()[0]: rule.split()[1:] for rule in policy.split(";") if rule.strip()}
        for kind in ("style", "script"):
            for tag, inside in re.findall(rf"<{kind}\b([^>]*)>(.*?)</{kind}>", text, re.S):
                name = f"'sha256-{base64.b64encode(hashlib.sha256(inside.encode()).digest()).decode()}'"
                if inside and "ld+json" not in tag and name not in rules.get(f"{kind}-src", []):
                    yield f"a policy does not name the inline {kind} {inside.strip()[:50]!r}"


def look(browser, path, wanted):
    """What a browser says about a page."""
    page = browser.new_page()
    said = []
    page.on("console", lambda m: said.append(m.text) if "Content Security Policy" in m.text or "Content-Security-Policy" in m.text else None)
    page.on("pageerror", lambda e: said.append(str(e)))
    page.route("**/*googletagmanager.com/**", lambda r: r.fulfill(content_type="text/javascript", body=""))  # the policy is asked all the same, and nobody is counted
    page.goto(ADDRESS + path, wait_until="load")
    page.wait_for_timeout(1500)
    font, loaded = page.evaluate("document.fonts.ready.then(() => [getComputedStyle(document.body).fontFamily, [...document.fonts].some((f) => f.family.includes('Sansita') && f.status === 'loaded')])")
    if not font.replace('"', "").startswith("Sansita") or not loaded:
        yield f"the styles are not applied: the font of the page is {font}, and ours is {'' if loaded else 'not '}loaded"
    if page.query_selector(".after .next"):  # the card after the demo plays a video of YouTube, whoever played the demo
        page.route("**/iframe_api", lambda r: r.fulfill(content_type="text/javascript", body=YOUTUBE))
        page.route("**/embed/**", lambda r: r.fulfill(content_type="text/html", body="plays"))
        page.evaluate("document.querySelector('.after .next').click()")
        page.wait_for_timeout(1500)
        if not any("youtube-nocookie.com/embed/" in f.url for f in page.frames):
            yield "the video on the card after the demo does not play"
    # Cloudflare adds a counter of its own to live pages. We do not use it, and our policy refuses it: that one message is expected.
    yield from (f"the browser says: {text[:160]}" for text in said if not text.startswith("Loading the script 'https://static.cloudflareinsights.com/beacon.min.js/"))
    page.close()


bad = 0
with sync_playwright() as p:
    browser = p.chromium.launch()
    for path, wanted in PAGES.items():
        found = [*headers(path, wanted), *look(browser, path, wanted)]
        print(f"{'FAIL' if found else 'ok  '} {path}")
        for line in found:
            print(f"     {line}")
        bad += len(found)
    browser.close()
print(f"{ADDRESS}: {f'{bad} faults. Do not deploy, or roll back' if bad else 'holds'}")
sys.exit(bool(bad))
PY
