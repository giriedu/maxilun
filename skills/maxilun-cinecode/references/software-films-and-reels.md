# Software Product Films & Coding-Session Highlight Reels

Production standards for two code-driven software video formats: (1) camera-style product films cut from live application captures, and (2) swipeable highlight reels built from real engineering sessions. Both pipelines encode deterministic `h264 / yuv420p` MP4 deliverables without generic fade-slide templates.

---

## 1. Filming Software Like Real Footage (Hard-Cut Product Films)

When a launch trailer, hero loop, or feature teaser must look photographed through a physical lens rather than screen-recorded:

1. **Brief & Shot List First**: Plan a tight sequence of 4 to 8 distinct shots (establishing desk/display angle, tight macro push-in on a key interaction, rack-focus transition across a dashboard column, clean multi-page tour cut) with explicit duration in frames (`24 fps` or `30 fps`, typically `1.2s–3.5s` per cut).
2. **Capture at Native Device Resolution**: Record or snapshot the running web or desktop application at crisp `2x` DPR matching the target display aspect ratio (`16:9` desktop, `9:16` vertical social, `1:1` feed), with realistic domain data populated — zero placeholder lorem text or default browser debug chrome.
3. **Physical Camera Motion, Never UI Bouncing**: Move the virtual camera along one disciplined axis per shot (slow dolly push-in, measured lateral pan, subtle rack focus between foreground bezel and mid-screen action). Avoid frantic zoom-rotate spins that make UI typography unreadable.
4. **Hard Cuts Over Mushy Crossfades**: Join shots cleanly on hard cuts aligned to audio transients or state completions (button click → immediate response cut). Reserve dissolves strictly for explicit time-passage beats.
5. **Deterministic Frame Encoding**: Render frames sequentially at target resolution and assemble with FFmpeg (`-c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart`), verifying frame `0`, mid-shot, and final-frame readability before delivery.

---

## 2. Coding-Session Highlight Reels

When summarizing shipped features or recent engineering sessions into a browsable local web feed and exportable social clips:

1. **One Session Equals One Reel**: Parse verifiable session artifacts (git commit diffs, before/after UI renders, passing test outputs, CLI proofs) into concise 10–25 second vertical (`9:16`) or widescreen (`16:9`) visual stories.
2. **Evidence-First Beats**: Lead each reel with the concrete user-visible outcome (rendered screen or measured latency/test delta), follow with one focused architectural/code beat, and close with the verification verdict. Never fabricate metrics not present in session logs.
3. **Interactive Local Feed & Export**: Serve a lightweight local HTML/React viewer supporting keyboard/swipe navigation (`ArrowUp`/`ArrowDown` or vertical snap scroll), instant replay, pause/mute controls, `prefers-reduced-motion` static card mode, and per-reel deterministic MP4 export via Remotion or FFmpeg.

