import { defineConfig } from "astro/config";

export default defineConfig({
  site: "https://bloodymary.dev",
  outDir: "../out/site",
  compressHTML: true, // spaces between words and links count
  build: { inlineStylesheets: "always", assets: "_a" },
  devToolbar: { enabled: false },
});
