// Puts the page of capabilities together: the words of data/capabilities.js, what `bm` says of itself, and the lines of the scenes.
// It stops the build when a feature is missing on the page, or when a line that the page shows is not in the scene.
import fs from "node:fs";
import path from "node:path";
import { asks, groups as written } from "../data/capabilities.js";
import bm from "../data/features.json";

const root = path.resolve(process.cwd(), "..");
const read = (file) => JSON.parse(fs.readFileSync(path.join(root, file), "utf8"));
const clips = read("examples/capabilities/clips.json");
const fail = (text) => { throw new Error(`capabilities: ${text}`); };
const counted = (text) => text.replace(/\{(\w+)\}/g, (_, name) => bm.counts[name] ?? fail(`bm counts no "${name}"`));

/** JSON as a person would set it: on one line while it fits. */
function print(value, room = 66, indent = "") {
  const flat = JSON.stringify(value, null, 1).replace(/\n\s*/g, " ").replace(/([[{]) /g, "$1").replace(/ ([\]}])/g, "$1");
  if (typeof value !== "object" || value === null || flat.length + indent.length <= room) return flat;
  const inner = `${indent}  `, list = Array.isArray(value);
  const rows = Object.entries(value).map(([key, v]) => inner + (list ? "" : `"${key}": `) + print(v, room, inner));
  return `${list ? "[" : "{"}\n${rows.join(",\n")}\n${indent}${list ? "]" : "}"}`;
}

/** The lines of a scene at a place like `actors/rex/keys`, where a thing of a list is named by its id. */
function excerpt(scene, name, [place, fields]) {
  let at = scene, key = "", within = scene;
  for (key of place.split("/")) {
    within = at;
    at = Array.isArray(at) ? at.find((x) => x?.id === key) ?? at[key] : at?.[key];
    if (at === undefined) fail(`${name} has nothing at ${place}`);
  }
  if (fields) at = Object.fromEntries((within === at || !Array.isArray(within) || at.id === undefined ? fields : ["id", ...fields.filter((f) => f !== "id")]).map((f) => [f, at[f] ?? fail(`${name} has no ${f} at ${place}`)]));
  return Array.isArray(within) ? print(at) : `"${key}": ${print(at)}`;
}

if (String(asks.map((a) => a.clip).sort()) !== String(clips.wall.tiles.map(([clip]) => clip).sort())) fail("the first sentence does not name what is on the wall");
const found = new Map();
const groups = written.map((group) => ({
  ...group,
  text: counted(group.text),
  highlights: group.highlights.map((h) => {
    const clip = clips[h.clip] ?? fail(`there is no clip "${h.clip}"`);
    const scene = read(clip.scene);
    const code = h.command ?? (h.lines ?? []).map((l) => excerpt(scene, clip.scene, l)).join("\n\n");
    const labels = h.labels && scene.actors.filter((a) => a.actions).map((a) => a.actions[0].type);
    const at = (clip.still - (clip.frames?.[0] ?? 0)) / (scene.canvas.fps ?? 24);
    return { ...h, labels, at: at.toFixed(2), text: counted(h.text), code, scene: clip.scene, width: clip.size[0], height: clip.size[1], kind: clip.alpha ? "picture" : clip.options || clip.strip ? "still" : "film" };
  }),
  list: group.list.map(([id, start, text, words = true]) => {
    const fits = bm.features.filter((f) => f.write.startsWith(start));
    if (fits.length !== 1) fail(`"${start}" fits ${fits.length} features of bm`);
    if (found.has(fits[0].write)) fail(`"${start}" stands on the page twice`);
    found.set(fits[0].write, id);
    return { id, text: counted(text), words: words ? fits[0].words : [], chapter: fits[0].chapter };
  }),
}));

const missing = bm.features.filter((f) => !found.has(f.write)).map((f) => `${f.name}: ${f.write}`);
if (missing.length) fail(`these features of bm are not on the page:\n  ${missing.join("\n  ")}`);
const ids = groups.flatMap((g) => [g.id, ...g.highlights.map((h) => h.id), ...g.list.map((i) => i.id)]);
const twice = ids.filter((id, i) => ids.indexOf(id) !== i);
if (twice.length) fail(`these addresses are given twice: ${twice.join(", ")}`);

export { asks, groups };
export const counts = bm.counts;
