# CineCode Reference Index

`maxilun-cinecode` uses the official Remotion React framework for new video projects. Its own guidance layers Maxilun's brief, art direction, motion choreography, and factuality requirements on top of Remotion's APIs and Agent Skills.

| Reference | Purpose | When to read |
|---|---|---|
| `remotion-workflow.md` | Project setup, official skill routing, preview-first production, storyboard, export boundary, licensing reminder | Every new video project or significant video edit |
| `visual-assets-workflow.md` | Original Maxilun process for still/footage briefs, continuity, asset review, and compositing | When creating or sourcing visual assets or footage |
| `composition-api.md` | Remotion `Composition`, `Sequence`, frame-driven animation, media, assets, Studio, and render orientation | Before writing or changing Remotion compositions |
| `video-production-pipeline.md` | Brief, production mode, art direction, shot list, motion-graphics quality and factuality gates | Complete promo, demo, explainer, or data-storytelling work |
| `soundtrack-audio-production.md` | Audio planning, score direction, narration, mix and timing | When the brief includes music, voice-over, or audio treatment |
| `auto-clip-pipeline.md` | Long video to platform shorts: staged cached pipeline, highlight scoring, sentence-snapped clip edges, platform profile table, captions, cost control, output QA | When cutting one long source into short clips, captions, covers, or post copy |
| `html-frame-rendering.md` | Deterministic capture of seekable HTML/CSS/JS animation: seek model, time virtualization, readiness gate, frame-exact video, capture and encode rules, determinism checks | When embedding foreign web animation (GSAP, WAAPI, Lottie, Three.js) into a render or auditing render determinism |
| `motion-graphics-remotion.md` | Advanced Remotion package patterns (`@remotion/transitions`, `@remotion/paths`, `@remotion/three`, `@remotion/captions`, `@remotion/noise`) and SVG data provenance | When building scene transitions, vector path draws, 3D video canvases, or word-synced captions |
| `component-registry-workflow.md` | Copy-in component registry adoption: project readiness, catalog selection, storyboard-first composition, release-note videos, upgrade tracking, licence hygiene | When building video from prebuilt Remotion components or adding a single animation/transition |
| `generative-media-direction.md` | Routing between generative and programmatic paths, still-first prompting, image-to-video, social cutdowns, finishing, QA gates, provenance | When planning or checking AI-generated images, GIFs, or clips that feed a composition |
| `software-films-and-reels.md` | Hard-cut lens-styled software product films (2x DPR capture, shot list, physical camera moves, FFmpeg yuv420p) and swipeable coding-session highlight reels | When filming software like real footage for launch trailers or turning coding sessions into exportable highlight reels |
| `scripts/cinecode_check.py` | Static Remotion determinism audit + `ffprobe` (`yuv420p`, frame count, duration) verification runner | Run before handing off any composition or rendered video |
| `../maxilun-motion/references/choreography-styles.md` | Motion language, signature catalog, and frame choreography concepts | When a video needs authored motion direction |
| `../maxilun-craft/references/design-md/index.md` | Brand and visual-system references | When supplied brand tokens/references do not cover the brief |

## Framework boundary

- New projects use the official `create-video` starter or the Remotion project already present in the target workspace (legacy homegrown renderers are retired).
- New projects use the official `create-video` starter or the Remotion project already present in the target workspace.
- Remotion is source-available under a proprietary license. See `remotion-workflow.md` and the current official license terms for eligibility.
- Remotion composes and renders code-defined media. AI video footage must come from a separate generator or user-provided assets, then be edited and overlaid in Remotion.
