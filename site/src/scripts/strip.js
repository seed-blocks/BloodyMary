// The frames of one act, as examples/site/acts/pack.py packs them: keys, and for every other frame the places in which it differs from its key.
// Keys stay as pictures around the present frame; the small pictures are decoded ahead. What is not there yet is never shown empty: the nearest frame stands in.
const AHEAD = 16, BEHIND = 8, KEYS = 4;

export class Strip {
  constructor(name) {
    this.name = name;
    this.head = null;
    this.parts = {}; // bytes of a (keys) and b (the rest), with how many have come
    this.pictures = new Map(); // frame -> ImageBitmap
    this.waiting = new Set();
    this.onready = () => {};
  }

  /** Loads the keys ("a") or the rest ("b"), once. Frames become usable while the file still comes. */
  load(part) {
    return (this.parts[part] ??= { bytes: null, got: 0, done: this.#fetch(part) }).done;
  }

  async #fetch(part) {
    const response = await fetch(`/acts/${this.name}.${part}`);
    if (!response.ok) throw new Error(`${response.status} ${response.url}`);
    const reader = response.body.getReader();
    let first = new Uint8Array(0), into = null;
    if (part === "b") {
      await this.load("a");
      into = this.#room("b");
    }
    for (;;) {
      const { done, value } = await reader.read();
      if (done) break;
      if (into) {
        into.bytes.set(value, into.got);
        into.got += value.length;
      } else { // the head stands before the keys
        const joined = new Uint8Array(first.length + value.length);
        joined.set(first);
        joined.set(value, first.length);
        first = joined;
        const long = first.length > 4 ? new DataView(first.buffer).getUint32(0, true) + 4 : Infinity;
        if (first.length < long) continue;
        this.head = JSON.parse(new TextDecoder().decode(first.subarray(4, long)));
        into = this.#room("a");
        into.bytes.set(first.subarray(long));
        into.got = first.length - long;
      }
      this.onready();
    }
  }

  #room(part) {
    let end = 0;
    this.head.frames.forEach(([from, long], i) => { if ((i % this.head.every === 0) === (part === "a")) end = Math.max(end, from + long); });
    const room = this.parts[part];
    room.bytes = new Uint8Array(end);
    return room;
  }

  get length() { return this.head?.frames.length ?? 0; }

  #key(frame) { return frame - (frame % this.head.every); }

  #has(frame) { return this.pictures.has(frame) || this.head.frames[frame][1] === 0; }

  /** Whether a frame can be drawn now. */
  ready(frame) {
    return this.pictures.has(this.#key(frame)) && this.#has(frame);
  }

  #decode(frame) {
    if (frame < 0 || frame >= this.length || this.pictures.has(frame) || this.waiting.has(frame)) return;
    const [from, long] = this.head.frames[frame], part = this.parts[frame % this.head.every ? "b" : "a"];
    if (!long || !part?.bytes || part.got < from + long) return;
    this.waiting.add(frame);
    createImageBitmap(new Blob([part.bytes.subarray(from, from + long)], { type: "image/webp" })).then((picture) => {
      this.waiting.delete(frame);
      this.pictures.set(frame, picture);
      this.onready();
    }, () => this.waiting.delete(frame));
  }

  /** Decodes what the next moments need and lets go of the rest. `way` is 1 forwards and -1 backwards. */
  prepare(frame, way = 1) {
    if (!this.head) return;
    const { every } = this.head, key = this.#key(frame);
    this.#decode(key);
    this.#decode(frame);
    for (let i = 1; i <= KEYS; i++) {
      this.#decode(key + way * i * every);
      this.#decode(key - way * i * every);
    }
    for (let i = 1; i <= AHEAD; i++) this.#decode(frame + way * i);
    for (let i = 1; i <= BEHIND; i++) this.#decode(frame - way * i);
    for (const [at, picture] of this.pictures) {
      const far = Math.abs(at - frame);
      if (far > (at % every ? AHEAD + BEHIND : every * (KEYS + 1.5))) {
        picture.close();
        this.pictures.delete(at);
      }
    }
  }

  drop() {
    for (const picture of this.pictures.values()) picture.close();
    this.pictures.clear();
  }

  /** Draws the frame, or the nearest one that is there, and `ground` over it in the mode `multiply`: the frames are packed on white,
      and a blend mode of the style sheet is lost where a browser gives the canvas a layer of its own. Gives the frame that it drew, or -1. */
  draw(context, frame, ground) {
    if (!this.head) return -1;
    let at = -1;
    for (let i = 0; i < this.length && at < 0; i++) {
      if (frame - i >= 0 && this.ready(frame - i)) at = frame - i;
      else if (frame + i < this.length && this.ready(frame + i)) at = frame + i;
    }
    if (at < 0) return -1;
    const key = this.#key(at);
    context.fillStyle = "#fff";
    context.fillRect(0, 0, this.head.w, this.head.h);
    this.#lay(context, key);
    if (at !== key) this.#lay(context, at);
    context.globalCompositeOperation = "multiply";
    ground(context);
    context.globalCompositeOperation = "source-over";
    return at;
  }

  #lay(context, frame) {
    const [, long, ...boxes] = this.head.frames[frame], picture = this.pictures.get(frame);
    if (!long) return;
    for (let i = 0, y = 0; i < boxes.length; i += 4) {
      const [left, top, w, h] = boxes.slice(i, i + 4);
      context.drawImage(picture, 0, y, w, h, left, top, w, h);
      y += h;
    }
  }
}
