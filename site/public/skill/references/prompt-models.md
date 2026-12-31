# Choose an image model

Read it before you send a picture brief to a model: what each image model takes, and how to word it there.

[Asset recipes](prompts.md) · [Exact prompts](prompt-originals.md)

Maker guides linked below, consulted **2027-01-01**. **TESTED** means we inspected output from the named model on that date. **ADAPTED** means maker guidance plus our proposed wording, **not run**. Settings refer to the named interface, not necessarily a third-party wrapper. Check access and cost before uploading anything. Never switch to a paid provider silently.

Unless a vector route is explicit below, plan for **raster**. “Vector animation” describes the look. Request PNG, inspect actual alpha and, if needed, use a flat key absent from the subject. A checkerboard painted into RGB is not transparency. Quote only the lettering to appear; proofread spaces and repeated letters. For exact titles, typeset separately. Specify size in settings, not just prose. Keep one approved image as the identity source for every edit; a seed doesn't replace it.

## GPT Image

**TESTED — GPT Image 2 via `gpt-image-2-codex`.** The [originals](prompt-originals.md) produced the modern cast, pose and view sheets, branding, pop-up town and isolated scenery. On the new keeper, one generation returned both a cutout and a keyed alternative. The keyed version carried through five angles, a chart illustration and eight mouth poses. Not a guarantee of alpha, registration or counts.

Use a paragraph for one subject; for sheets give the identity first, then material, background, ordered cells and invariants. Upload the cast first, the geometry example second. Say “Image 1 fixes the face and cloth. Image 2 supplies only the pose; ignore its ink lines.” For repairs start from the original, state what must stay and change one defect. Use 1024×1536 for figures, 1536×1024 for sheets. Put a wordmark's exact string before its styling.

**ADAPTED — API controls, not the subscription trial.** [OpenAI cookbook](https://developers.openai.com/cookbook/examples/multimodal/image-gen-models-prompting-guide.md): where available, GPT Image 2 has preview `background="transparent"` with PNG/WebP; drop the key-colour sentence. [Image API](https://developers.openai.com/api/docs/guides/image-generation) and [prompt guide](https://developers.openai.com/api/docs/guides/image-prompting): on supported GPT-Image-2.6 projects use Flare for iterations or Sunburst for detail. For a mark request `output_format: "svg"`, `n: 1`; even an SVG edit starts from raster input. Inspect paths before using them.

## Nano Banana (Gemini image)

**TESTED 2027-01-01 — [Nano Banana 2](https://ai.google.dev/gemini-api/docs/models/gemini-3.1-flash-image), returned model `gemini-3.1-flash-image`.** Three single-image calls to `generateContent`, `responseModalities: ["IMAGE"]`, `imageConfig.imageSize: "1K"`. All three returned JPEGs, not alpha cutouts.

**1. A-pose, text only** (`aspectRatio: "2:3"`, 848×1264). Explain why the gaps matter:

> I am preparing a character for cut-out animation, where every limb is cut and moved separately. Draw an old lighthouse keeper with a silver beard, brown skin, a yellow knitted cap, a cobalt blue pea coat with exactly four brass buttons, a cream turtleneck, charcoal trousers and yellow rubber boots. Show him alone, full body from cap to boot soles, facing right at three quarters, in a relaxed A-pose: arms about 35 degrees away from the body, elbows slightly bent, open relaxed hands with all fingers visible. The background must be visible between the legs and between each arm and the coat. Leave a margin on every side. Modern vector animation look: no outlines, clean rounded shapes, soft two-tone shading, a warm rim light. Flat pure magenta #FF00FF background with no shadow, no reflection of the magenta on the figure, no text or labels.

The whole body fit, both arms cleared the coat and the boots separated. But the coat had **six** buttons and thin outlines. The corner was RGB 255,48,252, not 255,0,255. Sample the actual field for [keying](sprites.md). Fix unwanted details **before** reusing the master.

For each next call attach that same original JPEG as the first `inlineData` part (`mimeType: "image/jpeg"`), then the linked prompt as the text part. Both used `aspectRatio: "3:2"` and returned 1264×848. Don't feed the turnaround into the poster.

**2. [Five-view turn](prompt-originals.md#keeper-turn).** All five angles appeared in order, with the same six buttons despite the repeated request for four. The arms dropped against the coat and one violet floor shadow joined the figures. Use the sheet for angles, not as five cut-ready bodies. For a movable arm, request the view alone and specify a continuous wedge of magenta between sleeve and coat.

**3. [Chart](prompt-originals.md#chart).** Blue ink connected bottle to whale, the waves stood up from the map and the upper left stayed clear. The keeper became a simplified, pale figure and a second lighthouse appeared. Use this as a layout; composite the approved character separately when identity matters.

**ADAPTED, not tested — other Gemini variants and multi-reference edits.** [Google image guide](https://ai.google.dev/gemini-api/docs/image-generation) · [Nano Banana 2.1](https://ai.google.dev/gemini-api/docs/models/gemini-nano-banana-2.1.md). In Interactions set `response_format` to image, `aspect_ratio` to `2:3` or `3:2`, `image_size` to `2K` for larger sheets. For Nano Banana 3 use `background: "transparent"` there when available; for 2.1 plan a key. Quote exact lettering. With two inputs name each role: “Keep the yellow-capped keeper from the first image. Borrow only the open stance of the grey mannequin in the second. Leave a triangle of clear magenta between each sleeve and coat.”

## Seedream — ADAPTED

[BytePlus prompt guide](https://docs.byteplus.com/docs/en/modelark/seedream-4-0-5-0-prompt-guide.md) · [multi-image input and sizes](https://docs.byteplus.com/docs/en/modelark/image-generation-tutorial.md). Use short, direct natural-language instructions. Describe the operation and what each numbered input contributes. For a contact sheet request **one image**, not sequential outputs. Choose 2K on 5.0 Pro/Flash or 5.5, set the wide composition explicitly, and key magenta. Put exact text in double quotes and specify its position.

> Dress the figure in Image 2 as the keeper in Image 1. Replace the face, cap, beard and coat with those of Image 1. Preserve Image 2’s stance and framing. Render in the rounded, two-tone style of Image 1 on uniform magenta.

## FLUX.2 [pro] / [max] — ADAPTED

[Black Forest Labs prompting guide](https://docs.bfl.ai/guides/prompting_guide_flux2) · [reference limits](https://docs.bfl.ai/guides/prompting_unified_reference). Lead with subject and action, then style and context. Prefer a few concrete sentences. No negative prompt: convert prohibitions to visible positives. Number inputs, tie colours to objects and quote the exact title with placement. Try 1024×1536; budget reference pixels too ([pro] has a combined input/output limit of 9 MP).

> The keeper from image 1 stands in the stance of image 2, palms forward, boots apart. Full-length cutout with ample border. Smooth edgeless two-tone shapes, cobalt coat, four brass buttons. Uniform #FF00FF fills the frame around him and all limb gaps. Even studio illumination.

## Ideogram — ADAPTED

[Prompt basics](https://docs.ideogram.ai/prompting/prompting) · [models](https://docs.ideogram.ai/create/models) · [references](https://docs.ideogram.ai/create/reference-images). For type, put one short literal first, then describe hierarchy and spacing. Use plain language; structured JSON is useful for multiple text regions on 4.x. Start at 2K landscape. For a recurring character on 4.5 attach the approved picture in References or insert its named Character pill; choose **Size** with references. Use a key for that route. The separate 4.0/3.0 Transparent models take no reference images.

> “Blue Buoy” — one centred horizontal wordmark. Heavy navy serifs, clear space between words. The counter of the final o is a yellow buoy with a navy rim. Warm white field. The two words are the only lettering.

## Recraft V4 Vector — ADAPTED

[Recraft prompt guide](https://www.recraft.ai/docs/prompt-engineering-guide/prompting-with-recraft-v4) · [model IDs and sizes](https://www.recraft.ai/docs/api-reference/models/recraft-v4) · [style references](https://www.recraft.ai/docs/v4-styles-creation-guide). Select `recraftv4_vector` for actual SVG, square for an icon or landscape for type. Describe contours, overlaps and negative space, not camera effects. Quote any exact headline. A `style_id` made from consistent examples fixes the rendering language, not the face: repeat the character silhouette and proportions. Inspect the SVG for an unwanted background shape; remove it before rasterizing to RGBA or transferring paths to `shape`.

> Square icon. A single bell-shaped navy buoy, broad flat base, one yellow circle cut into the upper third. Two cream semicircles under one heavy shared eyelid. Four closed solid shapes with generous gaps. Outside the silhouette is empty.

## Midjourney — ADAPTED

[Edit Model](https://docs.midjourney.com/hc/en-us/articles/48495453462797-Edit-Model) · [Omni Reference](https://docs.midjourney.com/hc/en-us/articles/36285124473997-Omni-Reference) · [aspect ratio](https://docs.midjourney.com/hc/en-us/articles/31894244298125-Aspect-Ratio). For V8.X/V9 attach the keeper via **Edit with prompt** (up to four references); keep Style Reference distinct from identity. Identify the subject by the yellow cap. Use a short visual description; specify ratio, not pixels. For V7 only, use one `--oref` URL instead. Keep lettering short in double quotes. Prefer one view per request when precise sheet layout matters.

> Yellow-capped keeper from the reference, full body, strict right profile, level gaze, separated boots, open hands, rounded two-tone cartoon cutout, solid magenta field --ar 2:3

## Qwen Image — ADAPTED

[Alibaba Cloud editing guide](https://www.alibabacloud.com/help/en/model-studio/qwen-image-edit-guide) · [API reference](https://www.alibabacloud.com/help/en/model-studio/qwen-image-generation-and-editing-api-reference). For Qwen Image 3.0 Pro on DashScope, put images in order then one text item. Use short change/keep instructions in spatial order. Start with a 1024×1536 source and specify matching output dimensions for an isolated part. Name the input by position, quote old and new text on replacements, and preserve the rest explicitly.

> In the first image keep only the sleeve on the viewer’s left, cuff and hand. Complete the shoulder with the cloth from the second image. Keep the hand position, size, shading and canvas unchanged. Fill all other pixels with flat magenta.

## Imagen 4 — ADAPTED, legacy only

[Google's endpoint table](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/imagen/4-0-generate) lists Imagen 4 generation endpoints for discontinuation on 2026-06-30. Use Gemini for new work. For reproducing a still in a deployment that retains Imagen 4, follow the [Imagen prompt guide](https://cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide): subject, setting, style. Text-to-image, not a reference edit. Repeat the same visual description; don't rely on identity across views. Use 3:4 or 16:9, a key colour and at most a short quoted title.

> Full-length silver-bearded lighthouse keeper in a cobalt coat and yellow boots, standing alone against pure magenta. Flat two-tone illustration, warm rim light, ample margin.
