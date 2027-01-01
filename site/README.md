# bloodymary.dev

The page is static and made with [Astro](https://astro.build). It works without scripts. With a measurement id in `src/data/analytics.js` it counts visits with Google Analytics, without advertising; without one it loads nothing from other servers.

```sh
site/make.sh                                        # builds everything into out/site
site/make.sh pictures                                # draws the clips of the documentation whose scene has changed
site/make.sh demo WIDE.mp4 PHONE.mp4 SCENE.json 101  # the same, with a new demo; its captions are the lines of SCENE, its still is second 101
examples/site/acts/build.sh first                   # draws an act of the start page again; without a name all, with `sheet` the paper
```

It needs `out/bm`, Node 22, Python 3, ffmpeg and cwebp.

| Place | Holds |
|---|---|
| `src/pages`, `src/sections`, `src/styles`, `src/scripts` | the page |
| `src/data/site.js` | names, links and facts of the page |
| `src/data/capabilities.js` | the words of `/capabilities/`. The build stops when a line of `bm features` is missing there |
| `src/data/features.json` | what `bm` says about itself. `capabilities.py` writes it |
| `public/media/can/` | the clips of that page. `examples/capabilities/film.py` makes them from the scenes beside it |
| `src/scripts/strip.js`, `acts.js` | the scroll plays the acts: frames out of `public/acts`, decoded ahead, onto a canvas |
| `src/data/acts.json` | how many frames an act has, when which words stand there, real lines of its scene. `build.sh` writes it |
| `public/cards/`, `src/data/cards.json` | the picture beside a link to each page. `examples/site/cards/cards.py` draws them; a new guide or recipe needs its words there |
| `src/data/measured.json` | numbers from the README of the engine. `make.py` writes it |
| `docs.py`, `src/docs`, `src/content` | the documentation at `/docs/`, with [Starlight](https://starlight.astro.build). Its text is `skills/bloodymary/references`: change it there. `docs.py` writes the pages, their Markdown and `index.json`, and stops the build when something in them does not hold |
| `public/docs/media` | clips and stills for it, drawn by `bm`; `made.json` knows from which scenes |
| `public/` | what is served as it is. `make.sh` writes `llms.txt`, `llms-full.txt`, `features.md`, `evidence.md`, `schema.json`, `skill/`, `.well-known/`, the icons and the card |
| `public/_headers` | types, caching and the security policy; its hashes are filled in after the build |

To look at it while you work: `cd site && npm run dev`. With the worker and the headers: `node site/serve.mjs`. The player of the demo: `uv run site/demo_test.py`.

## Deploy

1. Run `site/make.sh demo ...` once: git does not keep the demo's files. A file may weigh 25 MiB at most.
2. Check what Cloudflare makes of it, with a recent wrangler: `npx wrangler@latest dev --port 8799 --upstream-protocol https`, and beside it `site/check.sh http://127.0.0.1:8799`. Deploy only when it holds.
3. `wrangler deploy` in the root of the repository. `wrangler.jsonc` names the domain; `worker/index.js` adds https, parts of videos and the documentation as Markdown (`Accept: text/markdown`) (`node --test worker/*.test.mjs`). Neither holds a secret.
4. `site/check.sh https://bloodymary.dev` at once. When it fails: `wrangler rollback`.
5. There, switch off "Block AI bots" and the managed `robots.txt`: both would shut out the only visitors that matter.
