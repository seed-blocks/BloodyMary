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

// The still of the film waits until somebody scrolls or sees it.
const film = document.querySelector("video"), play = document.querySelector(".play");
play.hidden = false;
play.onclick = () => { film.play(); film.focus(); };
film.addEventListener("play", () => { play.hidden = true; });
const near = () => film.classList.add("near");
addEventListener("scroll", near, { once: true, passive: true });
new IntersectionObserver(([e], self) => { if (e.isIntersecting) { near(); self.disconnect(); } }).observe(film);

if (document.documentElement.classList.contains("live")) begin();
