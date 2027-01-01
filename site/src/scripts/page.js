import { begin } from "./acts.js";
import "./demo.js";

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

if (document.documentElement.classList.contains("live")) begin();
