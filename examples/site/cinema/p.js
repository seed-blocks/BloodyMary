(() => {
  const $ = (s, from = document) => from.querySelector(s), $$ = (s, from = document) => [...from.querySelectorAll(s)];

  // The line for the agent
  const copy = $("#copy"), line = $("#line");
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

  // The film starts silent, so its captions start visible, whatever the browser prefers.
  const film = $("#film");
  film.textTracks[0].mode = "showing";

  // Moving pictures: a still that turns into a film when it comes near, and rests when it is out of sight.
  const calm = matchMedia("(prefers-reduced-motion: reduce)"), tall = matchMedia("(max-aspect-ratio: 1/1)");
  let still = calm.matches;
  const pictures = $$("[data-film]").map((el) => ({ el, name: el.dataset.film, video: null, seen: false }));
  const see = (p, seen) => {
    if (p.seen === seen) return;
    p.seen = seen;
    if (!seen || still) return p.video?.pause();
    if (!p.video) {
      const v = p.video = document.createElement("video");
      v.muted = v.playsInline = v.loop = true;
      v.setAttribute("aria-hidden", "true");
      v.tabIndex = -1;
      v.src = `/media/${p.name}.webm`;
      v.onloadeddata = () => p.el.append(v);
    }
    p.video.play().catch(() => {});
  };

  // The noises of the fight, from its first tick
  const sound = $("#fight-sound"), hear = $("#hear"), fight = pictures.find((p) => p.name === "fight");
  sound.controls = false;
  hear.hidden = false;
  const quiet = () => { sound.pause(); hear.textContent = "Hear the fight"; };
  sound.onended = quiet;
  hear.onclick = () => {
    if (!sound.paused) return quiet();
    sound.currentTime = 0;
    if (fight.video) fight.video.currentTime = 0;
    sound.play().then(() => { hear.textContent = "Quiet, please"; }).catch(quiet);
  };

  if (calm.matches) return; // the building stays a page

  // ---------------------------------------------------------------- the building
  document.documentElement.classList.add("js");
  const walk = $("#walk"), stage = $(".stage"), world = $(".world"), rows = $(".rows"), pitch = $(".pitch"), desk = $(".desk"), shush = $(".shush");
  stage.prepend(pitch); // it stands in front of the glass
  desk.hidden = false;

  // The plan, in units: across, down and into the house. The eye is at 0, 0 and the floor at 430. First for a wide window, then for a tall one.
  const EYE = 1200, FLOOR = 430;
  let plan;
  const draw = () => {
    const t = tall.matches, E = t ? 4000 : 3400, far = t ? 8200 : 7000;
    const at = [
      [".facade", 0, -50, 0], [".word", t ? 0 : -275, t ? -350 : -305, -2], [".board", t ? 0 : 265, t ? -215 : -300, -2],
      [".floor", 0, FLOOR, E / 2, "rotateX(90deg)"], [".ceiling", 0, -470, E / 2, "rotateX(90deg)"], [".side.left", -750, -20, E / 2, "rotateY(90deg)"], [".side.right", 750, -20, E / 2, "rotateY(-90deg)"],
      [".neon", 0, t ? -400 : -350, t ? 560 : 700], [".end", 0, 20, E], [".usher", t ? -235 : -400, FLOOR - 125, E - 60],
      [".ground", 0, 545, E + 1850, "rotateX(86.4deg)"], [".wing.left", -1330, -110, E + 1850, "rotateY(90deg)"], [".wing.right", 1330, -110, E + 1850, "rotateY(-90deg)"],
      [".arch", 0, -60, far], [".screen", 0, -130, far + 12], [".curtain.left", -424, -126, far + 6], [".curtain.right", 424, -126, far + 6, "scaleX(-1)"],
    ];
    const path = [[0, 0, 0, t ? -40 : -25], [.35, 0, 0, t ? -40 : -25], [1.3, t ? 1000 : 1080, 0, 0]];
    $$(".poster").forEach((p, i) => {
      const left = i % 2 === 0, d = t ? 1000 + 500 * i : 900 + 900 * Math.floor(i / 2), x = (left ? -1 : 1) * (t ? 150 : 470);
      at.push([p, x, -20, d, `rotateY(${(left ? 1 : -1) * (t ? 6 : 16)}deg)`]);
      if (t) path.push([1.55 + .48 * i, d + 160, x * .8, 0], [1.75 + .48 * i, d + 260, x * .8, 0]);
    });
    if (!t) path.push([3.9, 3750, 0, 0]);
    path.push([4.6, E + 1150, 0, 0], [4.95, E + (t ? 1250 : 1310), 0, 0], [5.75, E + (t ? 1290 : 1360), 0, 0], [6.2, E + 1400, 0, 0], [7.2, t ? 5900 : 6720, 0, t ? -70 : -105], [10.8, t ? 5930 : 6735, 0, t ? -70 : -105]);
    // The rows: who sits where. The first ones notice you.
    if (!rows.childElementCount) furnish();
    seats.forEach((s, i) => at.push([s, (i % 2 ? 1 : -1) * ((t ? 70 : 130) + 434), 300, E + 1300 + Math.floor(i / 2) * 350 - (t ? 0 : 380)]));
    for (const g of guests) at.push([g.el, g.side * ((t ? 70 : 130) + 114 + 217 * g.seat), g.beast ? 20 : 45, E + 1300 + g.row * 350 - (t ? 0 : 380) + 14]);
    const u = Math.max(innerWidth / (t ? 640 : 1600), innerHeight / (t ? 1100 : 1000));
    plan = { t, u, path, planes: at.map(([el, x, y, d, turn = ""]) => ({ el: typeof el === "string" ? $(el, world) : el, x, y, d, turn, deep: /9/.test(turn) })) };
    stage.style.setProperty("--u", `${u}px`);
    for (const p of plan.planes) {
      p.el.style.transform = `translate3d(calc(${p.x * u}px - 50%), calc(${p.y * u}px - 50%), ${-p.d * u}px) ${p.turn}`;
      p.off = null;
    }
    last = -1;
    wake();
  };

  // Everybody in the rows is one transparent picture of 25 frames: 0-5 from behind, 6 turning, 7-18 looking at you, 19 turning back, 20-24 from behind.
  const seats = [], guests = [], PEOPLE = ["gran", "bot", "man", "girl", "boy", "prof", "cat", "teen", "dog", "boss"];
  const sheets = new Map();
  const furnish = () => {
    for (let i = 0; i < 8; i++) { const s = document.createElement("div"); s.className = "seats plane"; rows.append(s); seats.push(s); }
    //            row, side, seat, who, turns round
    const places = [[0, -1, 0, 0, 1], [0, 1, 0, 1, 1], [0, -1, 1, 2, 1], [0, 1, 1, 3, 1], [1, -1, 0, 4, 1], [1, 1, 0, 5, 1], [1, -1, 1, 6, 1], [1, 1, 2, 7, 1], [2, 1, 0, 8, 1], [2, -1, 1, 9, 1], [2, -1, 2, 5], [2, 1, 2, 0], [3, -1, 0, 7], [3, 1, 1, 2], [3, -1, 2, 3], [3, 1, 3, 4], [1, 1, 3, 9], [1, -1, 3, 1]];
    for (const [row, side, seat, who, turns] of places) {
      const el = document.createElement("canvas");
      el.className = "guest plane";
      el.width = 240; el.height = 264;
      rows.append(el);
      guests.push({ el, pen: el.getContext("2d"), row, side, seat, name: PEOPLE[who], beast: who === 6 || who === 8, turns, frame: 0, drawn: -1, wait: 0 });
    }
  };
  const sheet = (name) => {
    if (!sheets.has(name)) { const img = new Image(); img.src = `/media/${name}.webp`; img.onload = wake; sheets.set(name, img); }
    return sheets.get(name);
  };

  // Where the walk stands: x, y and depth of the camera at a place of the scroll, eased between its marks.
  const camera = (s) => {
    const { path } = plan;
    let i = path.findIndex((k) => k[0] > s);
    if (i < 0) return path.at(-1);
    const a = path[i - 1] ?? path[0], b = path[i], k = Math.min(1, Math.max(0, (s - a[0]) / (b[0] - a[0] || 1)));
    // The way in is steady; the way across is soft.
    const soft = k * k * (3 - 2 * k), slow = b[1] - a[1] > 1500 && b[0] > 6 ? soft : k;
    return [s, a[1] + (b[1] - a[1]) * slow, a[2] + (b[2] - a[2]) * soft, a[3] + (b[3] - a[3]) * soft];
  };
  const clamp = (x) => Math.min(1, Math.max(0, x));

  let last = -1, now = 0, target = 0, top = 0, room = 1, awake = false, beat = 0, ticked = 0, chosen = false, playing = false;
  const measure = () => { top = walk.getBoundingClientRect().top + scrollY; room = innerHeight; read(); };
  const read = () => { target = (scrollY - top) / room; wake(); };

  const place = (s) => {
    const { u, planes, t } = plan, [, c, x, y] = camera(s);
    world.style.transform = `translate3d(${-x * u}px, ${-y * u}px, ${c * u}px)`;
    for (const p of planes) {
      const d = EYE + p.d - c, off = !p.deep && (d < 40 || d > 6200) || p.deep && (p.d < 3000 ? c > 5100 : c < 1500);
      if (off !== p.off) { p.off = off; p.el.classList.toggle("off", off); }
    }
    pitch.style.opacity = 1 - clamp((s - .3) / .3);
    pitch.style.visibility = s > .6 ? "hidden" : "visible";
    const open = clamp((s - 6.45) / .75), wide = open * open * (3 - 2 * open);
    for (const [el, way] of curtains) el.style.transform = `${el.dataset.base} translateX(${wide * -46}%) scaleX(${1 - wide * .92})`;
    stage.classList.toggle("dark", s > 5.7);
    desk.classList.toggle("on", s > 7 && s < 10.9);
    shush.classList.toggle("on", s > 5.05 && s < 5.7);
    for (const p of pictures) if (world.contains(p.el)) { const d = EYE + plan.planes.find((q) => q.el.contains(p.el)).d - c; see(p, d > 200 && d < 2300 && s > .2); }
    if (s > 2.5) for (const n of PEOPLE) sheet(n);
    if (s > 4.5 && film.preload === "none") film.preload = "auto";
    // The film begins when the curtain is open, and waits when you leave. Whoever stops it by hand keeps it stopped.
    const show = s > 6.85 && s < 11.4;
    if (show !== playing) { playing = show; if (show) { if (!chosen && !still) film.play().catch(() => {}); } else film.pause(); }
  };
  film.addEventListener("pause", () => { if (playing && !film.ended) chosen = true; });
  film.addEventListener("play", () => { chosen = false; });

  const people = (time) => {
    if (time - ticked < 83) return;
    ticked = time;
    beat++;
    const late = now > 4.7 && now < 5.75;
    for (const g of guests) {
      const look = late && g.turns;
      if (look !== g.look) { g.look = look; g.wait = look ? g.row * 2 + g.seat * 2 + (g.side > 0) : g.row + g.seat; }
      if (g.wait > 0) g.wait--;
      else if (look) g.frame = g.frame < 6 ? 6 : g.frame >= 18 ? 11 : g.frame + (g.frame < 9 || beat % 2 ? 1 : 0);
      else if (g.frame > 5 && g.frame < 19) g.frame = 19;
      else if (g.frame === 19) g.frame = 20;
      else if (beat % 3 === 0) g.frame = (g.frame > 19 ? 0 : g.frame + 1) % 6;
      const img = sheet(g.name);
      if (g.drawn === g.frame || !img.complete || !img.naturalWidth) continue;
      g.drawn = g.frame;
      g.pen.clearRect(0, 0, 240, 264);
      g.pen.drawImage(img, g.frame % 5 * 240, Math.floor(g.frame / 5) * 264, 240, 264, 0, 0, 240, 264);
    }
  };

  // The camera follows the wheel with a little weight. It never moves the page.
  const step = (time) => {
    const gap = target - now;
    now = Math.abs(gap) < .0004 ? target : now + gap * .2;
    if (now !== last && now > -1 && now < 12) { last = now; place(now); }
    const hall = now > 3.6 && now < 11.8;
    if (hall && !still) people(time);
    if (!document.hidden && (now !== target || hall && !still)) requestAnimationFrame(step); else awake = false;
  };
  function wake() { if (!awake) { awake = true; requestAnimationFrame(step); } }

  const curtains = [[$(".curtain.left"), -1], [$(".curtain.right"), 1]];
  const lay = () => { draw(); for (const [el] of curtains) el.dataset.base = el.style.transform; measure(); };
  lay();
  now = target;
  tall.addEventListener("change", lay);
  let size = innerWidth;
  addEventListener("resize", () => { if (innerWidth !== size || Math.abs(innerHeight - room) > 160) { size = innerWidth; lay(); } }); // the bars of a phone come and go: no new plan for them
  addEventListener("scroll", read, { passive: true });
  document.addEventListener("visibilitychange", wake);

  const loud = $("#sound");
  const label = () => { loud.textContent = film.muted ? "Sound on" : "Sound off"; };
  loud.onclick = () => { film.muted = !film.muted; if (!film.muted && film.currentTime < 8) film.currentTime = 0; if (film.paused) film.play().catch(() => {}); };
  film.addEventListener("volumechange", label);
})();
