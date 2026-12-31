1. Build `out/bm`, then run `site/make.sh film FILM.mp4 examples/launch`: it fills `out/site` with what is to be deployed, and writes `film.mp4`, which git does not keep.
2. `wrangler deploy` in the root of the repository. `wrangler.jsonc` names the domain; `worker/index.js` adds https and parts of videos. Neither holds a secret.
3. There, switch off "Block AI bots" and the managed `robots.txt`: both would shut out the only visitors that matter.
