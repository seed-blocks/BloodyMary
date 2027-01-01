// The facts of the page. No price, no date and no promise stands in the markup.
export const URL = "https://bloodymary.dev";
export const title = "BloodyMary: an animation engine for AI agents, written in Blood";
export const what = "BloodyMary is an animation engine for AI agents, written in Blood, because somebody wanted to make a video. One JSON file goes in, and a film comes out.";
export const lead = "An animation engine written in Blood, because somebody wanted to make a video. One JSON file goes in, and a film comes out.";
export const caution = "Caution: pre-release. It was born yesterday.";
export const blood = "https://github.com/anomalyco/blood";
export const owner = { name: "Seed Blocks", legal: "Seed Blocks Pty Ltd", url: "https://seedblocks.com", email: "hello@seedblocks.com" };
export const voices = { name: "Vois Studio", url: "https://vois.so" };
export const copyright = `© 2026 ${owner.legal}.`;
export const license = { path: "/docs/licence/", name: "Modified MIT", text: "making films is free, for commercial purposes too. Building a commercial application on it?" };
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
  { path: "/#film", name: "Film" },
  { path: "/capabilities/", name: "Capabilities" },
  { path: "/docs/", name: "Docs" },
];
