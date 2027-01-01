// The videos lie over their stills only while they are in view. Everything of the page is there without this script.
const $ = (id) => document.getElementById(id);
const calm = matchMedia("(prefers-reduced-motion: reduce)");
const clips = [...document.querySelectorAll("[data-demo]")], hold = $("still"), status = $("copied");
let held = calm.matches, loud = null;
const seen = new Set();

function demo(clip) {
  if (clip.demo) return clip.demo;
  const src = innerWidth <= 700 && clip.dataset.demoTall || clip.dataset.demo, still = clip.querySelector("img");
  if (src.endsWith(".webp")) { // a transparent picture that moves by itself: it is exchanged for its still
    const first = still.src;
    return clip.demo = { play() { still.src = src; }, pause() { still.src = first; } };
  }
  const v = document.createElement("video");
  v.muted = v.loop = v.playsInline = v.disableRemotePlayback = true;
  v.preload = "auto";
  v.tabIndex = -1;
  v.setAttribute("aria-hidden", "true");
  v.src = src;
  if (clip.dataset.at) v.addEventListener("loadedmetadata", () => {
    if (v.muted) v.currentTime = clip.dataset.at; // only silent previews start at the still
  }, { once: true });
  v.hidden = true;
  v.addEventListener("playing", () => { v.hidden = false; clip.classList.add("rolling"); }, { once: true }); // the still stays until there is a picture
  clip.append(v);
  return clip.demo = v;
}

const run = (clip) => {
  if (seen.has(clip) && !document.hidden && (!held || clip === loud)) demo(clip).play()?.catch?.(() => {}); // a phone that saves power says no: the still stays
  else clip.demo?.pause();
};
const near = new IntersectionObserver((entries) => {
  for (const { target, isIntersecting } of entries) {
    seen[isIntersecting ? "add" : "delete"](target);
    if (!isIntersecting && target === loud) hush();
    run(target);
  }
}, { rootMargin: "0px", threshold: .25 });
clips.forEach((c) => near.observe(c));
document.addEventListener("visibilitychange", () => clips.forEach(run));

const label = () => { hold.textContent = held ? "Let them move" : "Hold still"; };
hold.hidden = false;
hold.onclick = () => { held = !held; label(); clips.forEach(run); };
calm.addEventListener("change", () => { held = calm.matches; label(); clips.forEach(run); });
label();

/* Sound, only when asked for, and one at a time */
function hush() {
  if (!loud) return;
  const clip = loud;
  loud = null;
  clip.demo.muted = true;
  clip.parentElement.querySelector(".hear").textContent = "Play with sound";
  run(clip);
}
for (const button of document.querySelectorAll(".hear")) {
  button.hidden = false;
  const clip = button.closest(".highlight").querySelector(".clip");
  button.onclick = () => {
    if (loud === clip) return hush();
    hush();
    loud = clip;
    const v = demo(clip);
    v.currentTime = 0;
    v.muted = false;
    seen.add(clip);
    button.textContent = "Sound off";
    v.play().catch(hush);
  };
}

/* The words for the agent */
for (const button of document.querySelectorAll(".copy")) {
  button.hidden = false;
  button.onclick = async () => {
    const said = button.parentElement.querySelector("q");
    try {
      await navigator.clipboard.writeText(said.textContent);
      button.textContent = status.textContent = "Copied";
      setTimeout(() => { button.textContent = "Copy"; status.textContent = ""; }, 2000);
    } catch {
      getSelection().selectAllChildren(said); // no clipboard here: leave the words selected
    }
  };
}

/* Where we are */
const groups = [...document.querySelectorAll(".group")], links = new Map([...document.querySelectorAll(".finder nav a")].map((a) => [a.hash.slice(1), a]));
let here;
const place = new IntersectionObserver((entries) => {
  for (const { target, isIntersecting } of entries) {
    if (!isIntersecting) continue;
    here?.classList.remove("here");
    here?.removeAttribute("aria-current");
    here = links.get(target.id);
    here.classList.add("here");
    here.setAttribute("aria-current", "true");
    const strip = here.closest("nav");
    if (strip.scrollWidth > strip.clientWidth) strip.scrollTo({ left: here.offsetLeft - strip.offsetLeft - 24, behavior: calm.matches ? "auto" : "smooth" });
  }
}, { rootMargin: "-30% 0px -65%" });
groups.forEach((g) => place.observe(g));

/* Find as you type */
const word = $("word"), count = $("count"), plain = (s) => s.toLowerCase().replace(/[’']/g, "'");
const things = groups.map((g) => ({
  group: g, head: plain(g.querySelector("h2").textContent), all: g.querySelector(".all"), box: g.querySelector(".highlights"),
  items: [...g.querySelectorAll(".highlight, .list li")].map((el) => ({ el, text: plain(el.matches("li") ? el.textContent : el.querySelector(".says").textContent) })),
}));
// a link of the page to something that the search has put away ends the search first
addEventListener("click", (e) => {
  const to = e.target.closest?.('main a[href^="#"]')?.hash.slice(1);
  if (to && $(to)?.closest("[hidden]")) { word.value = ""; word.oninput(); }
});
$("find").hidden = false;
$("find").onsubmit = (e) => { e.preventDefault(); groups.find((g) => !g.hidden)?.scrollIntoView(); };
word.oninput = () => {
  // each word of the search at the beginning of a word of the page, so that rain does not find grain
  const wanted = plain(word.value).split(/\s+/).filter(Boolean).map((w) => new RegExp(`(^|[^a-z0-9])${w.replace(/[^\w\s]/g, "\\$&")}`));
  let hits = 0;
  for (const { group, head, items, all, box } of things) {
    const named = wanted.length > 0 && wanted.every((w) => w.test(head));
    let shown = 0, listed = 0, large = 0;
    for (const { el, text } of items) {
      const fits = named || wanted.every((w) => w.test(text));
      el.hidden = !fits;
      if (fits) { shown++; el.matches("li") ? listed++ : large++; }
    }
    group.hidden = shown === 0;
    all.hidden = listed === 0;
    box.hidden = large === 0;
    links.get(group.id).parentElement.hidden = shown === 0;
    hits += shown;
  }
  $("nothing").hidden = hits > 0;
  count.textContent = wanted.length ? `${hits} found` : "";
  const book = document.querySelector(".book");
  if (wanted.length && Math.abs(book.getBoundingClientRect().top) > 4) book.scrollIntoView();
};
