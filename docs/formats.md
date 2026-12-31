# Files of other programs

The bytes that `bm import` reads and `bm export` writes, for whoever maintains the code. The code is the last word: `engine/pivot*.blood`, `engine/sticknodes*.blood` and `engine/native.blood`. `docs/scene.md` says what an import keeps.

A list `u16 n, n × X` is a count and then its items. `[X if c]` is there only when `c` holds. Numbers must be finite, and unless a table says otherwise nothing may be left at the end.

## Pivot

Little-endian. Angles are radians on the canvas, not counted from the parent; y points down. A transparency byte is 0 for solid and 255 for clear. A name is a length byte and Windows-1252 text, in version 4 Latin-1.

### `.piv`

The payload starts with its version, 2 to 5. A file is the payload itself, or one zlib stream that fills the file.

**Version 5**

| | |
|---|---|
| `u8` 5, `u32` width, `u32` height | 1 to 100000 |
| `u16 n`, `n - 1` backgrounds | number 0 is white and not stored |
| `u16 n`, `n - 2` figures | type 1 is built in and not stored; the first stored one is type 2 |
| `u32 n`, `n` keys | |
| `u32` frames a second | 1 to 1000 |
| [`u8` 1 when keys do not ease] | without it they ease |
| any bytes | kept, noted, meaning unknown |

- **Background:** `u8` kind, body, name. Kind 0 and 1 are an image, 2 is a `u32` colour, 3 (linear) and 4 (radial) are two `u32` colours and `f32` x1, y1, x2, y2 as shares of the canvas. Colours are `0xAARRGGBB`.
- **Image bytes:** `u64` where they end, counted from the start of the payload, then the bytes.
- **Figure:** `u8` flags, `u16 n` segments, `u16 n` bends of `u16` segment index and `f64` turn, [`u16 n` images if a segment is one], [`u16 n` texts if a segment is one], `u16 n` polygons, [`u16` place from back to front for each segment and then each polygon, unless flag 0x10], [outline if flag 0x40: `f32` width, `RGB`, transparency], name.
- **Segment:** `u16` parent joint (0 is the root), [`u16` joint], `f32` length, `f64` angle, `f32` thickness, [`u8` shape], [`u8` bits, of which bit 0 is "static"], [`RGB`], [transparency], [`u8` 1 and a second `RGB` and transparency, or 0], and for an image or a text `u16` index, `u8` reversed, `u8` mirrored. A set flag leaves its field out: 0x20 joint (then 1, 2, 3 …), 0x01 shape, 0x02 bits, 0x04 colour, 0x08 transparency, 0x80 second colour.
- **Shapes:** 0 line with round ends, 1 circle with a white inside, 2 image, 3 filled circle, 4 ring, 5 text, 6 line with square ends. A circle has the segment as its diameter.
- **Image:** `i32` x and y of the pixel at the segment's start, the same for its end, image bytes. When both are one point, the lower corners count.
- **Text:** `u32 n` UTF-16 units of the font name, `u8` style (1 bold, 2 italic, 4 underlined, 8 struck out), `u32` alignment, `u32 n` UTF-16 units of the text, `u8 n` glyphs, one for each different unit in order of first use, then `f32` x and y for each unit whose glyph draws something.
- **Glyph:** `u32` nodes, steps of four bits with the low half of a byte first, then all numbers as `f32`. Steps: 0 M, 1 L, 2 C, 3 Z, 4 V, 5 H. A C is three nodes and the others are one.
- **Polygon:** `u16 n`, `RGB`, transparency, `n × u16` joints, 0 for the root.
- **Key:** `u16` ticks (0 hides it), `u8` strength of the second background, `u16` background, [`u16` second background if that strength is not 0], `u16 n` figures, `n × u16` slots from back to front, `u8` 1 for the camera at rest or 0 and `f32` x, `f32` y, `f64` angle, `f32` size. The camera's x and y count from the middle of the canvas; its size is the share of the canvas in view.
- **Placed figure:** `u32` id, `u16` type, `f32` scale, `u32` tint `0xKKBBGGRR` where KK is its strength, transparency, [`u8` mirrored if the type has images or texts], `f64` angle for each segment, `f32` x, `f32` y, `u16` 0 or 1 and `f32` lengths, `u16` 0 or 1 and `f64` bends, `u8` 0 or 1 and a join: `u16` slot and `u16` joint of the figure that it hangs on.

The last key lasts one tick. An id ties a figure to itself in the next key.

**Versions 2 to 4** hold their poses, and have one colour for a whole figure: red in the low byte, and black when the high bit is set.

| | 2 | 3 | 4 |
|---|---|---|---|
| after the version | `u8` 1 if there is a background | | |
| width, height | `u32` each | same | same |
| backgrounds | `u8` 0 and a BMP | `u8 n`, `n - 1` | same |
| figures | `u8 n`, `n - 2` | same | `u16 n`, `n - 2` |
| keys | `u32 n` | same | same, at least 1 |
| time | 13 frames a second | `u32` milliseconds a frame | same |
| end | | [`u8` 0 or 1] | [`u8`] |

- **Segment, 24 bytes:** `u8` parent, `u8` joint, 2 bytes, `f32` length, `f64` angle, `f32` thickness, `u8` shape, `u8` static, 2 bytes. An image has `u8` index after that, and in version 4 `u8` mirrored.
- **Figure:** `u8 n` segments, [`u8 n` images if a segment is one], name.
- **Background:** `u8` kind, a BMP (0) or image bytes with a JPEG (1), name. Bytes behind the end marker of the JPEG are old rubbish.
- **Image:** in version 4 `u32` clear colour and a BMP. In 2 and 3 `u8` mode, `u16` width, `u16` height, `u32` clear colour and the pixels column by column: one byte into the 256 `RGBx` colours that follow (mode 3), or `BGR`.
- **Key:** [`u16` ticks, `u8` background from version 3 on], `n` figures (`u8`, in version 4 `u16`), [`n × u16` slots from back to front in version 4].
- **Placed figure:** [`u32` id in 4], type (`u8`, in 4 `u16`), `f32` scale, `u32` colour, [transparency in 4], [`u8` mirrored if the type has images], `f64` angles, `f32` x, `f32` y, and in version 4 `u8` 0 or 1 with `f32` lengths, `u8` 0 or 1 with `u16` slot and `u8` joint.

The built-in figures are `stickman` and, for version 2, `old_stickman` in `engine/pivot.blood`.

### `.stk`

One figure. `0x79` or `0x7A` and a zlib stream, or a zlib stream alone, holds a figure record of version 5 without its name. An old one is `[u8 version] u8 n, n` segments of 24 bytes, which only its length tells.

### Damaged files

Our reader opens a file when it can be sure of all the rest, and notes every repair:

- **An image whose end lies before its start or outside the file is lost.** The pointer may be there and wrong, or missing. Both are tried, for up to 16 readings of the file, and the first counts in which everything else is read to the last byte.
- **A join that names nothing is let go,** and so is one join in each ring of figures that hold each other. The figure stands at its own place.
- **An order with a number missing or twice** keeps each first mention; what is missing lies in front. Places of segments that are not places still say which is in front.
- **Figures that share an id in one key** are followed by their type and their turn among those of that type, and get ids of their own above the highest one.
- **An angle of more than twenty turns** in versions 2 to 4 is the angle of the figure at rest.

Everything else that does not fit is refused: a broken count, joint or type hides where the next field starts.

## Stick Nodes

Big-endian; a figure file before version 160 is little-endian. Angles are degrees from the parent and y points up. A colour is the bytes alpha, blue, green, red. A text is `i32` length and UTF-8. A flag is a byte, 0 or 1. The names of the fields that we pass over are not known to us for certain, so the code counts them and no more.

**Wrappers.** A `.stknds` project and a `.nodemc` clip are plain, gzip, or the nine bytes 1 to 9 and gzip. A `.nodes` figure is plain, or zlib or gzip that starts within the first bytes.

**Versions.** Every record depends on a version `v` and a build `b`. A figure states `b` from v403 on, a project from v401 and a clip from v402. `node`, `pose`, `style`, `instance`, `frame`, `header` and `trailer` in `engine/sticknodes_format.blood` are the tables: one function for each record, which both reads and writes it, field by field with the version that brought it. We write v431, build 117.

| File | Order |
|---|---|
| figure | version, [build], `f32` scale, colour, nodes depth first, [polyfills from v230], [connections from b38] |
| project | version, [build], name, header, figures with names, [sounds v160: names only], [sprites v400], [clips v300], frames, trailer |
| clip | version, [build], name, counts of frames, figures, [sprites v400] and sounds, thumbnails, timing, figures, sprites, sounds, frames |

- **Node:** kind (-1 root, 0 round segment, 1 segment, 2 circle, 3 triangle, 4 filled circle, 5 ellipse, 6 trapezoid, 7 polygon), id, looks, length, thickness, angle, colours, then `i32 n` children, and from b38 for each whether it hangs by a connector. A lower id is drawn first.
- **Frame:** settings, instances (0 figure with a pose for each node, 1 clip, 2 sprite, 3 group of sprites), joins from an instance to a node of another, [texts v150], view.
- **Sprite:** flags, pivot, size and plain RGB or RGBA rows from the top.
- **Canvas:** 1920 by 1080 with the origin at the lower left. The view's x and y are the lower left corner at zoom 1.
- A pose takes 63 bytes at v417, build 35, and 23 at v160, which the tests count by hand.

No Stick Nodes app has confirmed the files that we write.

## StykAnimate files

`.styk` (project), `.stkz` (figure) and `.stykmov` (clip) are read, not written. No file made by the program itself has been tried.

A file is a JSON document, or a container, little-endian:

| Bytes | |
|---|---|
| 4 | `STYK`, `STKZ` or `STMV` |
| 1, 1, 2 | version 1 or 2; packing 0 none, 1 zlib, 2 zstd; zeros |
| 8, 8, 32 | unpacked length, stored length and SHA-256 of the document |

Version 1 goes on with the document, packed by zlib. Version 2 goes on with `u32 n`, the document, `n` records of 64 bytes and the packed sections. A record is `u8` kind (1 numbers, 2 media), `u8` packing, 6 zeros, both lengths and the SHA-256 as above, 8 zeros.

Long values stand in the sections, and a text in the document says where: `S2B:type:section:offset:count` for numbers, `S2S:section:offset:length` for bytes, `S2D:section:offset:length:prefix` for a data URL, and `S2E:` before a text that only looks like one of these. The fields that we read are listed by name in `engine/pivot_native.blood`. They hold the same things as a Pivot file; every other field becomes a note.
