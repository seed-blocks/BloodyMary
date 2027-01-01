// The demo and what comes after it. Nothing of YouTube is loaded before somebody asks for a demo of it.
// At the end our own card takes the place of the player, before YouTube offers other videos.
const screen = document.querySelector(".screen"), act = screen.closest(".act");
const reel = screen.querySelector(".reel"), own = reel.matches("video"), button = screen.querySelector(":scope > .play");
const stand = screen.querySelector(".player"), after = screen.querySelector(".after"), title = after.querySelector("h3"), next = after.querySelector(".next");
const count = (name) => document.dispatchEvent(new CustomEvent("count", { detail: name })); // scripts/analytics.js hears it
const NEAR = .4; // seconds before the end in which the player goes

let player = null, watching = 0;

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
  script.onerror = failed;
  document.head.append(script);
}));

function leave() {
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

async function tube(link) {
  const id = link.dataset.demo, ours = link !== next;
  count(ours ? "demo_play" : "vois_click");
  leave();
  show(stand);
  let YT;
  try { YT = await api(); } catch { return elsewhere(link); } // something blocks it
  const place = document.createElement("div");
  stand.replaceChildren(place);
  player = new YT.Player(place, {
    host: "https://www.youtube-nocookie.com", videoId: id, width: "100%", height: "100%",
    playerVars: { autoplay: 1, controls: 1, rel: 0, modestbranding: 1, playsinline: 1, iv_load_policy: 3, cc_load_policy: ours ? 0 : 1, // our demo has its words in the picture
      origin: location.origin },
    events: {
      onReady: ({ target }) => { target.playVideo(); target.getIframe().focus({ preventScroll: true }); },
      onError: () => elsewhere(link),
      onStateChange: ({ data, target }) => {
        clearInterval(watching);
        const over = () => end(ours ? "demo_end" : "vois_end");
        if (data === YT.PlayerState.ENDED) over();
        if (data === YT.PlayerState.PLAYING) watching = setInterval(() => { if (target.getDuration() > 1 && target.getDuration() - target.getCurrentTime() < NEAR) over(); }, 100);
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
  if (own) reel.pause();
  player?.pauseVideo?.();
});

// The still waits until somebody scrolls or sees it
const near = () => screen.classList.add("near");
addEventListener("scroll", near, { once: true, passive: true });
new IntersectionObserver(([e], self) => { if (e.isIntersecting) { near(); self.disconnect(); } }).observe(screen);
