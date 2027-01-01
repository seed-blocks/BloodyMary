import { begin } from "./acts.js";

const $ = (id) => document.getElementById(id);
const copy = $("copy"), copied = $("copied"), line = $("line");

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

// The still of the demo waits until somebody scrolls or sees it.
const demo = document.querySelector("video"), play = document.querySelector(".play");
play.hidden = false;
play.onclick = () => { demo.play(); demo.focus(); };
demo.addEventListener("play", () => { play.hidden = true; });
const near = () => demo.classList.add("near");
addEventListener("scroll", near, { once: true, passive: true });
new IntersectionObserver(([e], self) => { if (e.isIntersecting) { near(); self.disconnect(); } }).observe(demo);

if (document.documentElement.classList.contains("live")) begin();
