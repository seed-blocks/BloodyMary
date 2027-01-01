import { readFile, readdir, writeFile } from "node:fs/promises";
import starlight from "@astrojs/starlight";
import { satteri } from "@astrojs/markdown-satteri";
import { defineConfig } from "astro/config";
import sidebar from "./src/data/sidebar.json" with { type: "json" }; // written by docs.py

/** Starlight writes the size of an icon and the depth of a list into a `style` of the tag, which our security policy forbids. docs.css has them. */
const plainTags = {
  name: "plain-tags",
  hooks: {
    "astro:build:done": async ({ dir }) => {
      const docs = new URL("docs/", dir);
      for (const file of await readdir(docs, { recursive: true })) {
        if (!file.endsWith(".html")) continue;
        const page = new URL(file, docs), text = await readFile(page, "utf8");
        await writeFile(page, text.replace(/(<[a-z]+ [^>]*?|<[a-z]+) style="--(?:sl-icon-size: ?[^";]*|depth: ?0);?"/g, "$1"));
      }
    },
  },
};

const own = (name) => `./src/docs/${name}.astro`;

export default defineConfig({
  site: "https://bloodymary.dev",
  outDir: "../out/site",
  compressHTML: true, // spaces between words and links count
  build: { inlineStylesheets: "always", assets: "_a" },
  devToolbar: { enabled: false },
  markdown: { processor: satteri({ features: { smartPunctuation: false } }) }, // an anchor and a flag keep their hyphens
  integrations: [
    // /docs/: its pages are written by docs.py. Search, code and copy buttons are our own, so that the pages need no WebAssembly and no style inside a tag
    starlight({
      title: "BloodyMary",
      favicon: "/favicon.svg",
      sidebar,
      customCss: ["./src/docs/docs.css"],
      components: { Head: own("Head"), Header: own("Header"), PageTitle: own("PageTitle"), Footer: own("Footer"), ThemeProvider: own("ThemeProvider"), MobileMenuFooter: own("Pages") },
      expressiveCode: false,
      pagefind: false,
      disable404Route: true,
      credits: false,
      tableOfContents: { minHeadingLevel: 2, maxHeadingLevel: 2 },
    }),
    plainTags,
  ],
});
