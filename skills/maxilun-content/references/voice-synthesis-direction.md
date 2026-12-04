# Multilingual Voice Synthesis, Narration & Caption Direction

Voiceover script timing, SSML phonetic control, audio ducking envelopes, and caption typography rules shared between `maxilun-content` and `maxilun-cinecode` (with visual gates synced to `maxilun-craft/references/measured-design-gates.md`).

---

## 1. Speaker Profile & Script Timing Budget

Define a locked voice brief before writing scene lines:

- **Language / Locale Tag**: Explicit BCP-47 tag (`id-ID`, `en-US`, `en-GB`, `ja-JP`) matching UI locale.
- **Voice Register**: Calibrated delivery style (`calm-technical`, `warm-editorial`, `crisp-documentary`) plus target cadence in words per minute:
  - English technical explainer: `135–155 WPM` (~`2.3–2.6 words/sec`).
  - Indonesian natural voiceover: `115–135 WPM` (~`1.9–2.25 words/sec`, slightly longer syllables per word).
- **Beat Alignment Rule**: Never pack a visual scene shorter than spoken duration plus breath room:

$$\text{minSceneFrames} = \left\lceil \left(\frac{\text{wordCount}}{\text{wordsPerSec}} + 0.45\text{s breathing buffer}\right) \times \text{fps} \right\rceil$$

---

## 2. Visual Caption & Lower-Third Gates (`measured-design-gates.md`)

On-screen kinetic captions and lower-thirds follow strict broadcast legibility math:

| Constraint | Hard Gate | Reason |
|---|---|---|
| Characters per line | `<= 42` characters (target `34–40` for mobile 9:16) | Prevents mid-phrase line wrap clipping |
| Simultaneous lines | Max `2` lines per cue | Protects center focal frame |
| Display duration | Min `1.0s`, Max `6.0s` per caption block | Avoids unreadable flash or stale burn-in |
| Reading velocity | `<= 18` chars/sec | Keeps comprehension effortless while viewing UI motion |
| Safe margin | `>= 10%` bottom safe zone (`108px` on `1080p`, `>= 180px` on `1920px` vertical reels) | Clears platform player chrome (YouTube/TikTok/Reels HUD) |
| Contrast scrim | `>= 4.5:1` (`AA`) text vs translucent pill/backdrop gradient | Preserves readability over bright UI screenshots |
| Phrase-boundary breaks | Split at prepositions/clauses, never orphan an article or conjunction (`"the /"`, `"di /"`, `"dan /"`) | Natural eye fixation |

---

## 3. SSML & Zero-Shot TTS Direction Patterns

Use minimal, deterministic SSML markers rather than punctuation hacks (`...` or ALL CAPS):

```xml
<speak xml:lang="id-ID">
  <prosody rate="96%" pitch="-1st">
    Grafik AST memetakan seluruh pemanggil fungsi
    <break time="280ms"/>
    sebelum satu baris kode pun diubah.
  </prosody>
</speak>
```

### Pronunciation Glossary Table
Provide explicit IPA or phonetic overrides for brand names, CLI commands, and bilingual acronyms so TTS engines never spell or mangle tokens inconsistently:

| Token | Preferred Spoken Form / IPA | Context Note |
|---|---|---|
| `p95` | `p ninety-five` / `pe sembilan puluh lima` | Never read as `"p nine five"` |
| `OAuth2` | `oh-auth two` | Distinct stress on `auth` |
| `kubectl` | `kube-control` (or project preference `kube-cuddle`) | Lock one pronunciation per series |
| `OKLCH` | `oh-kay-ell-cee-aitch` | Enunciate slowly with `150ms` lead pause |

---

## 4. Soundtrack & Ducking Handoff to `maxilun-cinecode`

Specify exact dialogue windows (`startSec`, `endSec`) alongside every spoken script so `maxilun-cinecode` can drive automated audio ducking (`interpolate` envelope):

- **Voiceover Active Window**: Bed music attenuated `-14 dB` to `-18 dB` below narration RMS (`-14 LUFS` dialogue target, true peak `<= -1.5 dBTP`).
- **Ramp Envelope**: Attack `200ms` (6 frames @ 30fps) before phrase onset; release `450ms` (14 frames @ 30fps) after phrase end to prevent pumping artifacts.
- **No-Talk Transitions**: Reserve `600ms–900ms` silent narration gaps around major UI camera pans or impact SFX hits (`whoosh`, keystroke click).
