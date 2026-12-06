# Editorial Presenter Film & Technical Tutorial Edit Pipelines

Structured workflows for turning raw talking-head, presenter, or screen-capture footage into crisp editorial films or technical tutorial videos without sloppy pacing, unreadable captions, or jarring jump cuts.

---

## 1. Archival / Editorial Presenter Film Workflow

Best for founder essays, documentary explainers, and calm monochrome/editorial monologues where pacing and framing carry the narrative:

1. **Transcript-First Rough Cut**: Generate word-level timestamps from the spoken audio track first. Trim dead silences (`> 0.65 s`), false starts, and verbal fillers strictly at natural breath/waveform zero-crossings (add `30–50 ms` audio crossfades so cuts never click).
2. **Visual Grammar & Restraint**:
   - Alternate cleanly between primary presenter framing (subtle `1.0 → 1.06` punch-in across beat transitions to mask dialogue cuts) and purposeful archival/B-roll or typographic plates.
   - Maintain one cohesive tonal look across the piece (e.g., high-key monochrome archival grade with calibrated midtone contrast and subtle `1 px` film grain—never stacked LUTs or rainbow overlays).
   - Hold typographic title cards and lower thirds for at least `60–90` frames (`2–3 s`) with generous margins (`>= 10%` safe zone).
3. **Audio Loudness & Bed Ducking**: Normalize spoken dialogue to `-16 LUFS` (stereo web delivery) with true peak `<= -1.5 dBTP`; duck ambient music beds `-14` to `-18 dB` under speech and raise gently only during deliberate visual pauses.

---

## 2. Technical Tutorial & Screen-Capture Edit Pipeline

Best for coding walkthroughs, product demos, and step-by-step instructional videos:

- **Hook in Under 12 Seconds**: Open by showing the finished working result (the running UI, terminal output, or resolved bug) before stepping into setup. Skip long animated logo stingers (`<= 1.5 s` max).
- **Dynamic Zoom & Cursor Focus**: On `1080p` / `4K` desktop captures, zoom smoothly (`1.3×–1.8×`, `220–320 ms` eased pan) onto the active code block or UI panel whenever font sizes would otherwise drop below legible phone viewing (`< 18 px` effective height).
- **Synchronized Callouts & Chapter Markers**:
  - Pair each procedural step with a clean chapter header (`01 / Schema`, `02 / Query`) and emit YouTube/player chapter timestamps (`00:00`, `01:42`, ...) directly from the Remotion/timeline scene boundaries.
  - Keep on-screen highlight arrows or code-line spotlights monochrome or single-accent (`maxilun-craft` tokens) and remove them immediately after the step completes.
- **Verification Gate**: Inspect rendered PNG snapshots at frame `0` (thumbnail readiness), mid-callout, and final frame, plus confirm `ffprobe` reports `h264`, `yuv420p`, matching audio/video stream durations (`drift <= 40 ms`), and zero silent drop-outs.
