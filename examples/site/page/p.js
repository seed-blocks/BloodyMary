(() => {
  const $ = (s) => document.querySelector(s);
  const copy = $("#copy"), line = $("#line"), living = $("#living"), still = $("#still");
  copy.hidden = false;
  copy.setAttribute("aria-live", "polite");
  copy.onclick = async () => {
    try {
      await navigator.clipboard.writeText(line.textContent);
      copy.textContent = "Copied";
      setTimeout(() => { copy.textContent = "Copy"; }, 2000);
    } catch {
      getSelection().selectAllChildren(line); // no clipboard here: leave the line selected
    }
  };

  // The sheet: first a still, then, when everything else is there, the film. It plays once to REST and repeats what follows.
  const REST = 7.5, tall = matchMedia("(max-aspect-ratio: 1/1)"), calm = matchMedia("(prefers-reduced-motion: reduce)");
  let held = calm.matches, film = null, seen = true;
  const alt = living.querySelector("noscript").textContent.match(/alt="([^"]*)"/)[1];
  const lay = () => {
    const shape = tall.matches ? "tall" : "wide", first = new Image(tall.matches ? 780 : 1600, tall.matches ? 1560 : 1000);
    first.alt = alt;
    first.fetchPriority = "high";
    first.src = `/media/hero-${shape}${held ? "" : "-first"}.webp`; // the whole picture, or its first moment
    film = null;
    living.replaceChildren(first);
    if (document.readyState === "complete") roll();
  };
  const roll = () => {
    if (held || film) return;
    const v = film = document.createElement("video"), shape = tall.matches ? "tall" : "wide";
    v.muted = v.playsInline = true;
    v.preload = "auto";
    v.tabIndex = -1;
    v.setAttribute("aria-hidden", "true");
    v.src = `/media/hero-${shape}.${v.canPlayType('video/webm; codecs="vp9"') ? "webm" : "mp4"}`;
    v.oncanplay = () => { v.oncanplay = null; if (film === v) { living.append(v); go(); } };
    v.onended = () => { v.currentTime = REST; go(); };
    still.hidden = false;
  };
  const go = () => { if (film && !held && seen && !document.hidden) film.play().catch(() => {}); else film?.pause(); };
  lay();
  addEventListener("load", roll);
  tall.addEventListener("change", lay);
  document.addEventListener("visibilitychange", go);
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; go(); }).observe(living);
  still.onclick = () => { held = !held; still.textContent = held ? "Move again" : "Hold still"; go(); };
})();
