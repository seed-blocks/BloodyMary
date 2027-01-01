# Security

## Report a problem

Write to [hello@seedblocks.com](mailto:hello@seedblocks.com) with "BloodyMary security" in the subject. Please do not open a public issue for it.

Tell us:

- the version (`bm --version`) and your system;
- the smallest scene, file or command that shows the problem;
- what an attacker could do with it.

We will answer you, and we will tell you when a repair is released. If you want, we name you in the changelog.

## Versions

BloodyMary is a pre-release. Only the [newest release](https://github.com/seed-blocks/BloodyMary/releases/latest) gets repairs.

## What counts

`bm` opens files that other people may have made: scenes, packs, pictures, fonts, sounds, and Pivot and Stick Nodes files. These are security problems, for example:

- a file makes `bm` read or write where it should not, or start a program that you did not ask for;
- a request to `bm mcp` leaves the folder given with `--root`;
- a small file makes `bm` use far more memory or time than its limits allow.

A wrong picture or a crash without such an effect is a normal fault. Please [open an issue](https://github.com/seed-blocks/BloodyMary/issues) for it.

## Good to know

- `bm` starts `ffmpeg` for MP4, WebM and sounds that are not WAV, and Vois Studio for `bm voice`.
- The language Blood is young, and its cryptography is not audited. Do not use `bm` to protect secrets.
