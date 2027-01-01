# Contributing

BloodyMary is a character animation and rigging engine for AI agents, written in [Blood](https://github.com/anomalyco/blood). People and agents are both welcome to work on it. It is a pre-release, so things still move.

## Good ways to help

- **Report a fault.** The best report is the smallest scene file that shows it, the command you ran, what you saw and what you expected. Add the output of `bm --version`, `bm check` and `bm critique --full`.
- **Improve the documentation.** If your agent had to guess, that is a fault in the docs. Tell us where.
- **Share a recipe.** A short scene that makes one good film and passes `bm check`.
- **Fix or add something in the engine.** For anything larger than a repair, open an issue first, so that nobody builds the wrong thing.

## Set up

1. Install Blood 0.0.28. The version is pinned.
2. Install `ffmpeg` if you want to render MP4 or WebM.
3. Build and check:

```sh
blood build bmcli.main --release -o out/bm
blood check
blood test engine/*_tests.blood cli/*_tests.blood
```

`engine/` is the library, `cli/` is the `bm` command, `skills/bloodymary/` is the source of all documentation, and `site/` is bloodymary.dev. `AGENTS.md` holds the full working rules. Point your agent to it.

## Before you open a pull request

- **One change for each commit,** with its code, tests and docs together, and a [conventional](https://www.conventionalcommits.org) message such as `fix(ik): keep the knee on its side`.
- **A test that fails without your change.**
- `blood check` and `blood lint` are clean, and the tests of what you touched pass.
- **Look at the motion.** For anything visible, render it and go through consecutive frames. Attach a strip or a short clip.
- Changed a text in `skills/`? Run `python3 -B tools/docs.py --book`.
- Never raise a limit of `bm critique` only to make a scene pass.

Using an AI agent is fine, and normal here. Say which one, and answer for its work as for your own.

## Your own work only

Send only what you wrote or may pass on. Do not copy or translate code, tests, art or presets from other projects. Name the paper or standard when a method is not yours, and the licence of every font, picture and sound.

## Licence of contributions

BloodyMary is [MIT with one condition](LICENSE) for commercial applications. By contributing, you keep the copyright in your work, and you

- license it under the same terms as the project, and
- allow Seed Blocks Pty Ltd to license it, as part of BloodyMary, under other terms as well, including commercial licences.

If you cannot agree to this, please open an issue instead of a pull request.

## Conduct

Be kind and be specific. Criticise the animation, not the animator. The tomato is the only one allowed to be rude.
