// The scroll of the visitor plays the acts. Each act is a tall section whose stage stays in the window; the way through it is the way through its frames.
// Nothing takes the scroll over: this only looks where the page stands, and follows it softly.
import { Strip } from "./strip.js";

const acts = [...document.querySelectorAll(".act")];
const tall = matchMedia("(max-aspect-ratio: 1/1)");
const shape = () => (tall.matches ? "tall" : "wide");
const papers = Object.fromEntries(["wide", "tall"].map((name) => [name, new Image()]));
const SOFT = 75; // milliseconds in which the picture comes most of the way to the finger

class Act {
  constructor(el) {
    this.el = el;
    this.name = el.dataset.act;
    this.stage = el.querySelector(".stage");
    this.canvas = el.querySelector("canvas");
    this.context = this.canvas.getContext("2d", { alpha: false });
    this.ground = (context) => this.#ground(context);
    this.beats = [...el.querySelectorAll("[data-from]")].map((node) => ({ node, from: +node.dataset.from, to: +node.dataset.to }));
    this.moved = el.querySelectorAll("[data-cam]");
    this.paper = el.querySelector(".paper");
    this.idle = el.dataset.idle !== undefined;
    this.now = 0;
    this.shown = this.breath = -1;
    this.reset();
  }

  reset() {
    this.strip = new Strip(`${this.name}-${shape()}`);
    this.strip.onready = wake;
    this.alive = this.idle ? new Strip(`${this.name}_idle-${shape()}`) : null;
    if (this.alive) this.alive.onready = wake;
    this.rest();
  }

  /** Lets go of all pictures. The still of the page stands in until there is something drawn again. */
  rest() {
    this.strip.drop();
    this.alive?.drop();
    this.stage.classList.remove("drawn");
    this.canvas.width = this.canvas.height = 0;
    this.shown = this.breath = -1;
  }

  /** The sheet below this canvas, on the very place of the sheet of the page. */
  #ground(context) {
    const k = this.canvas.width / this.across, off = (this.before + this.down) % tile;
    for (let y = -off - this.y; y < this.canvas.height / k; y += tile) context.drawImage(paper(), -this.x * k, y * k, this.stage.clientWidth * k, tile * k);
  }

  measure() {
    const top = this.el.getBoundingClientRect().top + scrollY;
    this.top = top;
    this.long = this.el.offsetHeight - this.stage.offsetHeight;
    const box = this.canvas.getBoundingClientRect(), stage = this.stage.getBoundingClientRect();
    [this.x, this.y, this.across] = [box.left - stage.left, box.top - stage.top, box.width];
    this.shown = this.breath = -1;
  }

  get frames() { return +this.el.dataset.frames; }

  /** The frame that the scroll asks for. */
  goal() { return Math.min(Math.max((scrollY - this.top) / this.long, 0), 1) * (this.frames - 1); }

  /** Gives the canvas the size of the frames. A new size empties it. */
  fit({ head }) {
    if (!head || (this.canvas.width === head.w && this.canvas.height === head.h)) return;
    this.canvas.width = head.w;
    this.canvas.height = head.h;
    this.shown = this.breath = -1;
  }

  show(frame) {
    this.fit(this.strip);
    const cam = this.strip.head?.cam;
    this.down = (cam ? cam[frame] : 0) * unit;
    if (!ready()) return this.place(frame);
    this.strip.prepare(frame, Math.sign(this.goal() - this.now) || 1);
    if (this.shown !== frame) {
      const drawn = this.strip.draw(this.context, frame, this.ground);
      if (drawn >= 0) this.stage.classList.add("drawn");
      else if (frame > 6) for (const first of this.el.querySelectorAll("[data-first]")) first.remove(); // somebody came into the middle: the best still instead of the first
      this.shown = drawn;
      this.canvas.dataset.frame = this.shown;
      this.breath = -1;
    }
    this.place(frame);
  }

  /** Puts the words and the paper where they stand at this frame. */
  place(frame) {
    for (const { node, from, to } of this.beats) node.classList.toggle("on", frame >= from && frame <= to);
    const words = this.strip.head?.words, down = this.down;
    const [x, y, turn] = words?.[frame] ?? [0, -down / unit, 0];
    for (const node of this.moved) node.style.transform = x || y ? `translate(${x * unit}px, ${y * unit}px) rotate(${turn}deg)` : "";
    this.paper.style.transform = `translateY(${-((this.before + down) % tile)}px)`; // the sheet goes on and on
  }

  /** While the visitor rests at the very beginning, a little life goes on. False as long as there is nothing of it to draw. */
  breathe(time) {
    if (!this.alive?.head || !ready()) return false;
    this.down = 0;
    this.fit(this.alive);
    const frame = Math.floor(time / 125) % this.alive.length;
    this.alive.prepare(frame);
    if (frame !== this.breath && this.alive.ready(frame)) {
      this.breath = frame;
      this.alive.draw(this.context, frame, this.ground);
      this.stage.classList.add("drawn");
      this.canvas.dataset.breath = frame;
      this.shown = -1;
    }
    if (this.breath < 0) return false;
    this.place(0);
    return true;
  }
}

let list = [], active = null, running = 0, last = 0, touched = false;

/** The picture of the paper, and whether it is there. */
const paper = () => papers[shape()];
function ready() {
  const sheet = paper();
  if (!sheet.src) {
    sheet.onload = wake;
    sheet.src = `/media/paper-${shape()}.webp`;
  }
  return sheet.complete && sheet.naturalWidth > 0;
}

let unit = 1, tile = 1; // pixels of the window for one of the drawing, and after how many the paper repeats

function choose() {
  let found = null;
  for (const act of list) if (scrollY >= act.top - 1) found = act;
  if (!found) found = list[0];
  if (found !== active) {
    active?.el.classList.remove("on");
    active?.el.dispatchEvent(new Event("leave"));
    active = found;
    active.el.classList.add("on");
    active.now = active.goal();
    const at = list.indexOf(active);
    list.forEach((act, i) => { if (Math.abs(i - at) > 1) act.rest(); });
  }
  const at = list.indexOf(active), next = list[at + 1];
  if (touched || at || scrollY > 24) active.strip.load("a").catch(() => {});
  if (touched || at || scrollY > 24) {
    active.strip.load("b").catch(() => {});
    next?.strip.load("a").catch(() => {});
    if (next && active.goal() > active.frames / 2) next.strip.load("b").catch(() => {});
  }
}

function frame(time) {
  running = 0;
  const passed = Math.min(time - last, 100);
  last = time;
  const goal = active.goal();
  document.documentElement.classList.toggle("away", scrollY > 24);
  active.now += (goal - active.now) * (1 - Math.exp(-passed / SOFT));
  if (Math.abs(goal - active.now) < .3) active.now = goal;
  const resting = active.now === 0 && goal === 0 && active.breathe(time);
  if (!resting) active.show(Math.round(active.now));
  if (resting || active.now !== goal) wake(); // a frame that is still to come wakes the page by `onready`
}

/** Asks for one more picture, if the window shows an act at all. */
function wake() {
  if (!running && active && !document.hidden) running = requestAnimationFrame(frame);
}

function measure() {
  unit = list[0].canvas.offsetWidth / (tall.matches ? 780 : 1600);
  tile = document.documentElement.clientWidth * (tall.matches ? 1800 / 780 : 1200 / 1600);
  let before = 0; // how far the view has gone down the sheet in the acts before
  for (const act of list) {
    act.measure();
    act.before = before;
    before += +act.el.dataset.down * unit;
  }
  const end = list.at(-1), foot = end.top + end.el.offsetHeight;
  document.body.style.backgroundPositionY = `${(foot - before - end.stage.offsetHeight) % tile}px`; // and joins what follows the last act
  choose();
  wake();
}

/** A link to an act leads to the place in it where there is something to see. */
function visit(id, behavior, focus = false) {
  const act = list.find((a) => a.el.id === id);
  if (!act) return false;
  if (focus) {
    act.el.tabIndex = -1;
    act.el.focus({ preventScroll: true });
  }
  scrollTo({ top: act.top + act.long * (+act.el.dataset.at || 0), behavior });
  return true;
}

export function begin() {
  list = acts.map((el) => new Act(el));
  measure();
  const touch = () => { touched = true; choose(); wake(); };
  addEventListener("scroll", touch, { passive: true });
  for (const sign of ["pointermove", "touchstart", "keydown"]) addEventListener(sign, touch, { once: true, passive: true }); // the first sign of somebody: the frames come now
  let width = innerWidth, form = shape();
  const sized = () => { // the bar of a phone comes and goes: that is no new size
    if (form === shape() && innerWidth === width && Math.abs(list[0].stage.offsetHeight - list[0].high) < 1) return;
    width = innerWidth;
    if (form !== shape()) {
      form = shape();
      list.forEach((act) => act.reset());
      live();
    }
    list[0].high = list[0].stage.offsetHeight;
    measure();
  };
  addEventListener("resize", sized);
  tall.addEventListener("change", sized); // Safari tells the new size first and the new shape later
  list[0].high = list[0].stage.offsetHeight;
  const live = () => { const { alive } = list[0]; alive?.load("a").then(() => alive.load("b")).catch(() => {}); };
  addEventListener("load", live);
  document.addEventListener("visibilitychange", wake);
  document.addEventListener("focusin", (event) => { // the keyboard goes to words that do not stand there now: go to their place
    const act = list.find((a) => a.el.contains(event.target)), beat = act?.beats.find(({ node }) => node.contains(event.target));
    if (!beat && act?.moved.length && scrollY > act.top) scrollTo({ top: act.top, behavior: "instant" }); // the headline has gone up: back to it
    if (beat && !(act === active && beat.node.classList.contains("on"))) scrollTo({ top: act.top + act.long * Math.min(beat.from + 4, beat.to) / (act.frames - 1), behavior: "instant" });
  });
  document.addEventListener("click", (event) => {
    if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    const link = event.target.closest?.('a[href*="#"]');
    if (!link || link.target || link.hasAttribute("download")) return;
    const url = new URL(link.href);
    if (url.origin === location.origin && url.pathname === location.pathname && url.search === location.search && visit(link.hash.slice(1), "smooth", true)) {
      event.preventDefault();
      history.pushState(null, "", link.hash);
    }
  });
  if (location.hash) {
    const id = location.hash.slice(1), act = list.find((a) => a.el.id === id);
    requestAnimationFrame(() => visit(id, "instant"));
    addEventListener("load", () => setTimeout(() => { if (act && Math.abs(scrollY - act.top) < 2) visit(id, "instant"); }, 100)); // Safari goes to the very beginning of the act once more
  }
  matchMedia("(prefers-reduced-motion: reduce)").addEventListener("change", () => location.reload());
}
