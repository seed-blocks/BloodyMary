// The facts of the page. No price, no date and no promise stands in the markup.
import cards from "./cards.json";
export const URL = "https://bloodymary.dev";
export const title = "BloodyMary: a character animation and rigging engine for AI agents, written in Blood";
export const what = "BloodyMary is a character animation and rigging engine for AI agents, written in Blood, because somebody wanted to make a video. One JSON file goes in, and a video comes out.";
export const lead = "A character animation and rigging engine written in Blood, because somebody wanted to make a video. One JSON file goes in, and a video comes out.";
export const caution = "Caution: pre-release. It was born yesterday.";
export const blood = "https://github.com/anomalyco/blood";
export const owner = { name: "Seed Blocks", legal: "Seed Blocks Pty Ltd", url: "https://seedblocks.com" };
export const voices = { name: "Vois Studio", url: "https://vois.so" };
export const copyright = `© 2026 ${owner.legal}.`;
export const license = { path: "/docs/licence/", name: "Modified MIT", text: "making videos is free, for commercial purposes too. Building a commercial application on it?", ask: "Ask for a licence" };
export const install = "npx skills add bloodymary.dev";

/** What the library holds: `bm features` lists the actions, `bm lib show humanoid` the poses. */
export const counts = { actions: 71, poses: 44 };
/** The votes of the round in which agents were told to use bm; docs/evidence.md has all rounds. */
export const votes = { bm: 28, own: 52, all: 80 };

/** What an agent can read here, in the order in which it should. */
export const reading = [
  { path: "/llms.txt", text: "What it is, when to use it, when not, and the loop." },
  { path: "/skill/SKILL.md", text: "The skill. Its other files are listed in /llms.txt." },
  { path: "/llms-full.txt", text: "The skill and the whole guide in one file." },
  { path: "/schema.json", text: "Every field of a scene. It is long. You will cope." },
];

/** What the header links to. */
export const pages = [
  { path: "/#demo", name: "Demo" },
  { path: "/capabilities/", name: "Capabilities" },
  { path: "/docs/", name: "Docs" },
];

/** The picture that stands beside a link to a page. examples/site/cards/cards.py draws them and says which page has which. */
export const cardNamed = (name) => ({ url: `${URL}/cards/${name}.jpg`, width: cards.width, height: cards.height, alt: cards.alts[name] });
export const cardOf = (path) => cardNamed(cards.pages[path] ?? "docs");

/** Questions of people and of machines. The first sentence of each answer stands alone; `more` follows it, and `link` goes on. */
export const questions = [
  { q: "What is BloodyMary?", a: "BloodyMary is a character animation and rigging engine for AI agents, written in Blood: an agent writes one JSON file, and the command bm turns it into a video.", more: "It moves figures, camera, type and effects, mixes the sound, and tells the agent what a viewer would notice before anybody has to watch.", link: { path: "/docs/", name: "Documentation" } },
  { q: "What is Blood?", a: "Blood is a young programming language, and BloodyMary is written in it.", more: "We did not make the language. Somebody wanted to make a video, tried Blood for it, and this is what came out.", link: { path: blood, name: "Blood on GitHub" } },
  { q: "Is BloodyMary free?", a: "Making videos with BloodyMary is free, for commercial purposes too.", more: "The licence is a modified MIT licence. Only a commercial application that contains or runs bm needs a licence of its own.", link: { path: "/docs/licence/", name: "Licence" } },
  { q: "Can I use the videos on YouTube?", a: "Yes, you can publish videos made with BloodyMary on YouTube, also when they earn money.", more: "The same holds for adverts and for work that clients pay for. Seed Blocks claims no rights in what you make.", link: { path: "/docs/licence/", name: "Examples on both sides" } },
  { q: "Can I download BloodyMary?", a: "Yes, BloodyMary is a free download for macOS on Apple silicon, Linux and Windows, and its source is public on GitHub.", more: "It is a pre-release. On other systems, for example an Intel Mac, you can try to build it with Blood 0.0.28, but we have not tested that.", link: { path: "https://github.com/seed-blocks/BloodyMary/releases", name: "Downloads on GitHub" } },
  { q: "What can BloodyMary not do?", a: "BloodyMary does not make photorealistic video, 3D worlds that a camera flies through, or animation inside a web page, and it does not edit video files.", more: `In our own test, agents that were told to use it lost to their own code, ${votes.own} votes to ${votes.bm}.`, link: { path: "/evidence.md", name: "All that was measured" } },
];

/** The demo. `player` is the one switch: "own" plays our copy, "youtube" the one there. `after` is the one video that is offered at the end of both. */
export const demo = { player: "own", youtube: "ocsyPU0R8Ck", after: { id: "z0y_Ls3y04Y", title: "AI Voiceovers, Podcasts & Audiobooks on Your Computer" } };
export const watch = (id) => `https://www.youtube.com/watch?v=${id}`;
