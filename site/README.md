1. Build `out/bm`, then run `site/make.sh film FILM.mp4 examples/launch`: it fills `out/site` with what is to be deployed, and writes `film.mp4`, which git does not keep.
2. `wrangler pages deploy out/site --project-name bloodymary`, then add the domain `bloodymary.dev` to the project in the Cloudflare dashboard.
3. There, switch off "Block AI bots" and the managed `robots.txt`: both would shut out the only visitors that matter.
