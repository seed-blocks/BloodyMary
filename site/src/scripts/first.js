const $ = (id) => document.getElementById(id);
const copy = $("copy"), copied = $("copied"), line = $("line"), living = $("living"), hold = $("hold");

copy.hidden = false;
copy.onclick = async () => {
  try {
    await navigator.clipboard.writeText(line.textContent);
    copy.textContent = copied.textContent = "Copied";
    setTimeout(() => { copy.textContent = "Copy"; copied.textContent = ""; }, 2000);
  } catch {
    getSelection().selectAllChildren(line); // no clipboard here: leave the line selected
  }
};

// The sheet is a picture first. When everything else is there, the film lies over it: it plays once to REST and repeats what follows.
const REST = 5.5;
const tall = matchMedia("(max-aspect-ratio: 1/1), (max-width: 1000px)");
const calm = matchMedia("(prefers-reduced-motion: reduce)");
let film = null, held = false, seen = true;

const go = () => {
  if (!film) return;
  if (held || !seen || document.hidden) film.pause();
  else film.play().catch(() => {}); // a phone that saves power says no: the picture stays
};

const roll = () => {
  film?.remove();
  film = null;
  hold.hidden = calm.matches;
  if (calm.matches || document.readyState !== "complete") return;
  const v = document.createElement("video"), shape = tall.matches ? "tall" : "wide";
  film = v;
  v.muted = v.playsInline = v.disableRemotePlayback = true;
  v.tabIndex = -1;
  v.setAttribute("aria-hidden", "true");
  v.src = `/media/hero-${shape}${v.canPlayType('video/mp4; codecs="av01.0.08M.10"') === "probably" ? "-av1" : ""}.mp4`;
  v.onended = () => { v.currentTime = REST; go(); };
  v.addEventListener("canplay", () => { if (film === v) { living.append(v); go(); } }, { once: true });
};

hold.onclick = () => {
  held = !held;
  hold.textContent = held ? "Move again" : "Hold still";
  go();
};
roll();
addEventListener("load", roll);
tall.addEventListener("change", roll);
calm.addEventListener("change", roll);
document.addEventListener("visibilitychange", go);
new IntersectionObserver(([e]) => { seen = e.isIntersecting; go(); }).observe(living);

// The still of the film further down waits until somebody scrolls or sees it.
const later = document.querySelector(".film video");
const near = () => later.classList.add("near");
addEventListener("scroll", near, { once: true, passive: true });
new IntersectionObserver(([e], self) => { if (e.isIntersecting) { near(); self.disconnect(); } }).observe(later);
