// The documentation without this script is whole: text, clips with controls, links to the Markdown. It adds the switch of the paper,
// the copy buttons, clips that play while they are seen, and the search over /docs/index.json.
const all = (query, from = document) => [...from.querySelectorAll(query)];

const root = document.documentElement;
for (const button of all("[data-theme-switch]")) {
  const show = () => button.setAttribute("aria-pressed", String(root.dataset.theme === "dark"));
  button.hidden = false;
  show();
  button.addEventListener("click", () => {
    root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
    try { localStorage.setItem("paper", root.dataset.theme); } catch {}
    show();
  });
}

async function copy(button, text) {
  const name = (button.dataset.name ??= button.textContent);
  try {
    await navigator.clipboard.writeText(await text());
    button.textContent = "Copied";
  } catch {
    button.textContent = "Could not copy";
  }
  setTimeout(() => (button.textContent = name), 1600);
}
for (const code of all("figure.code")) {
  const button = document.createElement("button");
  button.type = "button";
  button.className = "copy";
  button.textContent = "Copy";
  button.setAttribute("aria-live", "polite");
  button.addEventListener("click", () => copy(button, () => code.querySelector("code").textContent));
  code.prepend(button);
}
for (const button of all("[data-copy-page]")) {
  button.hidden = false;
  button.addEventListener("click", () => copy(button, async () => (await fetch(button.dataset.copyPage)).text()));
}

// A clip plays without sound while half of it is seen. Whoever pauses it keeps it paused; with reduced motion it never starts by itself.
const calm = matchMedia("(prefers-reduced-motion: reduce)");
const seen = new IntersectionObserver((entries) => {
  for (const { target, isIntersecting } of entries) {
    if (isIntersecting) {
      if (!calm.matches && !target.dataset.paused) target.play().catch(() => {});
    } else if (!target.paused) {
      target.dataset.byUs = "1";
      target.pause();
    }
  }
}, { threshold: 0.5 });
for (const clip of all(".clip video")) {
  clip.addEventListener("pause", () => { if (!clip.dataset.byUs && !clip.ended) clip.dataset.paused = "1"; delete clip.dataset.byUs; });
  clip.addEventListener("play", () => delete clip.dataset.paused);
  seen.observe(clip);
}

const box = document.querySelector("dialog.search");
const field = box.querySelector("input"), list = box.querySelector("ul"), said = box.querySelector(".said");
const kinds = { page: "Page", section: "Section", feature: "Feature", recipe: "Recipe", field: "Field", code: "Code", command: "Command", tool: "MCP tool" };
let entries, asked, at = -1;

function open() {
  if (box.open) return;
  box.showModal();
  field.select();
  asked ??= fetch("/docs/index.json").then((r) => r.json()).then((d) => {
    entries = d.entries.map((e) => ({ ...e, name: e.feature.toLowerCase(), text: `${e.feature} ${e.words} ${e.example}`.toLowerCase() }));
    find();
  }).catch(() => { said.textContent = "The index did not load. The page with every feature has the same lines: /docs/features/"; asked = undefined; });
}
function find() {
  const words = field.value.toLowerCase().split(/\s+/).filter(Boolean);
  at = -1;
  field.removeAttribute("aria-activedescendant");
  if (!entries || !words.length) { list.replaceChildren(); said.textContent = ""; field.setAttribute("aria-expanded", "false"); return; }
  const whole = words.join(" ");
  const hits = entries.filter((e) => words.every((w) => e.text.includes(w))).map((e) => {
    const last = e.name.split(".").at(-1);
    let rank = e.name === whole || last === whole ? 0 : e.name.startsWith(whole) || last.startsWith(whole) ? 2 : words.every((w) => e.name.includes(w)) ? 4 : 7;
    return { e, rank: rank + { page: 0, recipe: .1, code: .2, command: .3, tool: .4, section: .6, feature: .7, field: 1 }[e.kind] };
  }).sort((a, b) => a.rank - b.rank);
  list.replaceChildren(...hits.slice(0, 24).map(({ e }, i) => {
    const item = document.createElement("li"), link = document.createElement("a"), name = document.createElement("b"), kind = document.createElement("i"), text = document.createElement("span");
    item.id = `hit-${i}`;
    item.role = "option";
    link.href = e.page + (e.anchor ? `#${e.anchor}` : "");
    link.tabIndex = -1;
    name.textContent = e.feature;
    kind.textContent = kinds[e.kind];
    text.textContent = e.words;
    link.append(name, kind, text);
    link.addEventListener("click", () => box.close());
    item.append(link);
    return item;
  }));
  field.setAttribute("aria-expanded", String(hits.length > 0));
  said.textContent = hits.length > 24 ? `${hits.length} found, the nearest 24 are here` : hits.length ? `${hits.length} found` : "Nothing with these words. Try one word, or its singular.";
}
function step(by) {
  const items = [...list.children];
  if (!items.length) return;
  items[at]?.setAttribute("aria-selected", "false");
  at = (at + by + items.length + (at < 0 && by < 0 ? 1 : 0)) % items.length;
  items[at].setAttribute("aria-selected", "true");
  items[at].scrollIntoView({ block: "nearest" });
  field.setAttribute("aria-activedescendant", items[at].id);
}
for (const button of all("[data-find]")) { button.hidden = false; button.addEventListener("click", open); }
field.addEventListener("input", find);
box.addEventListener("click", (e) => { if (e.target === box) box.close(); });
field.addEventListener("keydown", (e) => {
  if (e.key === "ArrowDown" || e.key === "ArrowUp") { e.preventDefault(); step(e.key === "ArrowDown" ? 1 : -1); }
  if (e.key === "Escape") { e.preventDefault(); box.close(); } // by itself the first one only empties the field
  if (e.key === "Enter") { e.preventDefault(); list.children[Math.max(at, 0)]?.querySelector("a").click(); }
});
addEventListener("keydown", (e) => {
  if (e.key === "/" && !e.ctrlKey && !e.metaKey && !e.altKey && !/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName) || e.key.toLowerCase() === "k" && (e.metaKey || e.ctrlKey)) { e.preventDefault(); open(); }
});
