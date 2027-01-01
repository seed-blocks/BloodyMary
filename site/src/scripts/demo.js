// The demo and what comes after it. Nothing of YouTube is loaded before somebody asks for a video of it.
// At the end our own card takes the place of the player, before YouTube offers other videos.
const screen = document.querySelector(".screen"), act = screen.closest(".act");
const reel = screen.querySelector(".reel"), own = reel.matches("video"), button = screen.querySelector(":scope > .play");
const stand = screen.querySelector(".player"), after = screen.querySelector(".after"), title = after.querySelector("h3"), next = after.querySelector(".next");
const count = (name) => document.dispatchEvent(new CustomEvent("count", { detail: name })); // scripts/analytics.js hears it
const NEAR = .4; // seconds before the end in which the player goes
const PATIENCE = 10000; // milliseconds for YouTube to be ready: what is blocked often says nothing at all

let player = null, watching = 0;
let request = 0, pending = null; // each call of a player has its number, and what comes late of an older one counts no more; `pending` until it is ready

/** Shows one of the three: the demo in the page, the player of YouTube, or the card. */
function show(what) {
  for (const part of [reel, stand, after]) part.hidden = part !== what;
  if (button) button.hidden = what !== reel || !reel.paused;
}

let library;
/** The IFrame API of YouTube, once. */
const api = () => (library ??= new Promise((done, failed) => {
  window.onYouTubeIframeAPIReady = () => done(window.YT);
  const script = document.createElement("script");
  script.src = "https://www.youtube.com/iframe_api";
  script.onerror = () => { library = undefined; failed(); }; // the next click tries again
  document.head.append(script);
}));

function leave() {
  request++;
  clearTimeout(pending?.timer);
  pending = null;
  clearInterval(watching);
  player?.destroy();
  player = null;
  stand.replaceChildren();
}

function end(name) {
  leave();
  count(name);
  show(after);
  title.focus({ preventScroll: true });
}

/** It does not play here: a link in the place of the player. Nobody is sent away. */
function elsewhere(link) {
  leave();
  const way = document.createElement("a");
  way.href = link.href;
  way.textContent = "It does not play here. Watch it on YouTube";
  stand.append(way);
  way.focus({ preventScroll: true });
}

/** Somebody has gone on before the player was ready: nothing may play or take the focus behind their back. */
function cancel() {
  if (!pending) return;
  const { back } = pending;
  leave();
  show(back);
}

async function tube(link) {
  const ours = link !== next;
  if (!ours) count("vois_click");
  leave();
  const mine = request, current = () => mine === request;
  pending = { back: ours ? reel : after, timer: setTimeout(() => elsewhere(link), PATIENCE) };
  show(stand);
  let YT;
  try { YT = await api(); } catch { if (current()) elsewhere(link); return; } // something blocks it
  if (!current()) return;
  const place = document.createElement("div");
  stand.replaceChildren(place);
  let begun = false;
  player = new YT.Player(place, {
    host: "https://www.youtube-nocookie.com", videoId: link.dataset.demo, width: "100%", height: "100%",
    playerVars: { autoplay: 1, controls: 1, rel: 0, modestbranding: 1, playsinline: 1, iv_load_policy: 3, cc_load_policy: ours ? 0 : 1, // our demo has its words in the picture
      origin: location.origin },
    events: {
      onReady: ({ target }) => {
        if (!current()) return;
        clearTimeout(pending.timer);
        pending = null;
        target.playVideo();
        target.getIframe().focus({ preventScroll: true });
      },
      onError: () => { if (current()) elsewhere(link); },
      onStateChange: ({ data, target }) => {
        if (!current()) return;
        clearInterval(watching);
        const over = () => end(ours ? "demo_end" : "vois_end");
        if (data === YT.PlayerState.ENDED) over();
        if (data !== YT.PlayerState.PLAYING) return;
        if (ours && !begun) count("demo_play");
        begun = true;
        watching = setInterval(() => { if (target.getDuration() > 1 && target.getDuration() - target.getCurrentTime() < NEAR) over(); }, 100);
      },
    },
  });
}

const asked = (event) => event.metaKey || event.ctrlKey || event.shiftKey || event.button > 0; // into another window: a plain link
next.addEventListener("click", (event) => { if (!asked(event)) { event.preventDefault(); tube(next); } });
after.querySelector(".again").addEventListener("click", () => {
  if (!own) return tube(reel);
  show(reel);
  reel.currentTime = 0;
  reel.play();
  reel.focus({ preventScroll: true });
});
if (own) {
  let begun = false;
  button.hidden = false;
  button.addEventListener("click", () => { reel.play(); reel.focus({ preventScroll: true }); });
  reel.addEventListener("play", () => {
    button.hidden = true;
    if (!begun) count("demo_play");
    begun = true;
  });
  reel.addEventListener("ended", async () => {
    begun = false;
    if (document.fullscreenElement) await document.exitFullscreen().catch(() => {});
    end("demo_end");
  });
} else {
  reel.addEventListener("click", (event) => { if (!asked(event)) { event.preventDefault(); tube(reel); } });
}

// Somebody scrolls on: the demo waits
act.addEventListener("leave", () => {
  cancel();
  if (own) reel.pause();
  player?.pauseVideo?.();
});
new IntersectionObserver(([e]) => { if (!e.isIntersecting) cancel(); }).observe(screen); // where no act is played by the scroll

// The still waits until somebody scrolls or sees it
const near = () => screen.classList.add("near");
addEventListener("scroll", near, { once: true, passive: true });
new IntersectionObserver(([e], self) => { if (e.isIntersecting) { near(); self.disconnect(); } }).observe(screen);
