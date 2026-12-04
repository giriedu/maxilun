# Real-Time Speech Translation: Captions and Speech-to-Speech Architecture

Reference design for a system that listens to a speaker, shows translated captions within a second or two, and optionally speaks the translation. Covers capture, endpointing, streaming recognition, incremental translation with revision rules, synthesis and ducking, a latency budget, caption UX, a client/server wire protocol, failure handling, evaluation, and privacy. Provider-agnostic: swap any recognizer, translator, or voice engine behind the stage interfaces. Streaming trade-offs (stability versus speed) are the core problem; everything else is plumbing.

---

## 1. Product Modes

| Mode | Output | Distinguishing constraint |
|---|---|---|
| Captions only | Source and/or translated text | Lowest latency; text may revise visibly |
| Speech-to-speech | Translated audio over or beside source | Needs stable text before synthesis; echo and ducking control |
| Two-way conversation | Alternating speakers, both directions | Active-speaker switching; per-side language pair; turn boundaries |
| One-to-many broadcast | One source, many listener languages | One upstream call per target language; fan-out and quota matter |
| Recorded replay | Saved transcript and audio tracks | Final text only; align source and target by turn, not by clause |

Decide the mode first; it fixes the latency target and whether text may be revised after display.

---

## 2. Pipeline

```
mic/tab/file -> capture + resample -> VAD/endpointer -> streaming STT
   -> segment stabilizer -> incremental MT -> commit gate -> caption feed
                                                  \-> sentence queue -> TTS -> player (+ ducking)
```

Rules for the stage seams:
- Every stage consumes and emits **sequence-numbered** items (`segment_id`, `revision`) so late or duplicate events can be dropped or merged.
- Stages are connected by bounded queues; when a queue fills, apply the degrade ladder in section 9, never grow without limit.
- Keep source text, translated text, and audio as independent tracks with their own segment numbering. Recognizer and translator split clauses differently; pair them by whole utterance or speaking turn rather than pretending clause-level alignment exists.

---

## 3. Audio Capture

- Normalize to 16 kHz, mono, 16-bit PCM for upload; capture at the device rate and resample in an audio worklet off the main thread.
- Frame at 20 ms internally; send packets of 100-250 ms (never above one second) so network jitter does not stall recognition.
- Turn on echo cancellation and noise suppression for microphone input; disable them for clean line-in or file replay so speech is not distorted.
- Browser needs a user gesture and permission before capture; show the active device and a live level meter so a dead mic is obvious. Handle device unplug mid-session by pausing and prompting, not by silently sending silence.
- Tab or system audio capture and uploaded files go through the same pipeline; for files, pace sends at real time so downstream timing behaves like live.
- Keep a **ring buffer** of the last 10-30 seconds of sent audio on the client for reconnect replay.

---

## 4. VAD and Chunking

- Use a model-based voice activity detector, not raw energy alone; tune for the room (noisy rooms need a higher start threshold, soft speakers a lower one).
- Endpointing: open a segment with 200-300 ms of pre-roll; close after a hangover of 400-700 ms of silence. Shorter hangover lowers latency but splits sentences mid-thought; expose it as a per-mode setting.
- Force a cut at 15-25 seconds of continuous speech, preferring the lowest-energy point in the last few seconds, so recognizers with segment limits never see overlong input.
- If the upstream provider offers its own endpointing, use one VAD authority, not two; double endpointing causes dropped or doubled phrases.
- Silence upload policy: send continuous low-rate silence only if the provider needs keepalive audio; some bill by audio seconds, so prefer protocol heartbeats.

---

## 5. Streaming Recognition

- Consume two result classes: **partial** (volatile) and **final** (frozen for that segment). Never translate a partial as if it were final.
- Provide domain vocabulary as structured source-to-target pairs where the engine supports it (names, products, acronyms); cap the list to the provider limit and keep one fixed rendering per term across languages.
- Auto language detection costs latency and mislabels short utterances; prefer a user-selected source language, with detection only as a prompt to switch.
- Normalize before translation: inverse text normalization for numbers, dates, currency, restore punctuation and casing, strip filler tokens when the product allows.

---

## 6. Incremental Translation and Stability

Translating each partial from scratch makes captions flicker. Control it with a commit model:

1. **Stable prefix**: only text agreed across the last N recognizer hypotheses (N = 2 or 3) is eligible to translate. Everything after it is the mutable tail.
2. **Boundary-first commit**: commit at clause or sentence boundaries when punctuation restoration is confident; otherwise at a word-count lag of k words behind the newest stable word (a wait-k style policy, k tuned per language pair).
3. **Mutable tail window**: allow revision only inside the last M words or T milliseconds (for example 8 words or 1.5 s). Text older than that is frozen on screen and may not change.
4. **Context**: send the previous committed source and target segments as context so pronouns, terminology, and register stay consistent.
5. **Delay-prone content**: hold numbers, names, negations, and sentence-final verbs (verb-final languages) until their governing words arrive; wrong numbers are worse than slow numbers.
6. **Revision accounting**: every revision increments `revision` and records how many characters were erased; sustained high erasure means k is too small.
7. **Final pass**: when the recognizer finalizes a segment, re-translate the whole segment once with full context and replace the caption; this correction is allowed to reorder, and is the version saved to the transcript.
8. Deterministic decoding (temperature 0) for translation; vary only through explicit glossary or context.

For speech output, synthesize only **committed** text, one sentence or clause at a time. If a final pass changes already-spoken text, do not re-speak it unless the change alters meaning (number, polarity, named entity); then insert a short spoken correction.

---

## 7. Synthesis, Playback, and Ducking

- Queue by sentence; start synthesis as soon as a clause commits, stream audio chunks to the player as they arrive.
- Backlog control: measure queued speech duration. When translated speech lags the speaker by more than the budget, first raise speaking rate (up to about 1.2-1.3x), then drop low-value filler clauses, then fall back to captions only for the rest of the turn. Report each degrade step.
- Ducking: lower the original audio 12-18 dB while translated speech plays (fast attack of about 50 ms, release of 300-500 ms), restore on silence. Skip ducking when source and translation play on separate outputs or tracks.
- Echo hazard: if translated audio plays through speakers near the microphone, recognition feeds on its own output. Require headphones, mute capture during playback, or run acoustic echo cancellation with a reference of the playback signal.
- Voice: one consistent voice per target language per session; clone or custom voices need explicit speaker consent and are off by default.
- Cancel and flush queued speech immediately on stop, language change, or speaker switch.

---

## 8. Latency Budget

Targets for the time from a spoken word to its translated output ("ear-voice span"): captions 1-2.5 s at p50 and under 4 s at p95; spoken translation 2.5-4 s at p50 and under 6 s at p95.

| Stage | p50 budget | p95 budget | Main lever |
|---|---|---|---|
| Capture and packetize | 100-200 ms | 300 ms | Packet size |
| Uplink | 30-80 ms | 200 ms | Region, connection reuse |
| Endpoint decision | 0 (partials) or 400-700 ms (finals) | 900 ms | Hangover, VAD |
| Streaming recognition | 200-400 ms | 700 ms | Model choice, vocabulary |
| Stabilization wait | 300-800 ms | 1200 ms | Agreement N, lag k |
| Translation | 150-400 ms | 800 ms | Model size, context length |
| Synthesis first audio | 200-500 ms | 900 ms | Voice, chunking |
| Playback buffer | 80-150 ms | 300 ms | Jitter buffer |

Add per-stage timestamps to every event (`t_capture`, `t_stt`, `t_mt`, `t_commit`, `t_play`) so any slow path is visible from a single trace.

---

## 9. Failure, Reconnect, and Degradation

| Failure | Behavior |
|---|---|
| Socket drop | Back off with jitter (0.5 s doubling to 8 s), reopen with a fresh one-time ticket, send `resume` with the last acknowledged sequence, replay the ring buffer from there |
| Upstream recognizer error | Reconnect that stage only; keep translated captions alive from buffered finals; mark the gap visibly |
| Upstream quota or concurrency rejection | Drop extra target languages first, then speech, then show a clear message; never substitute fake output |
| Mic lost or silent for 60 s | Pause with a prompt; a protocol heartbeat is not audio, so do not count it as activity |
| Backlog above budget | Degrade ladder: faster speech, skip filler, captions only |
| Server restart | Persist committed finals incrementally so a crash loses at most the open segment |
| Clock skew | Use server-assigned monotonic sequence and relative offsets, not client wall time |

Fan-out cost: each target language is an independent upstream call, so cap the targets per session (for example 3) and the concurrent sessions per deployment; reject excess at session open with a clear code.

---

## 10. Caption UX

- Two lines, about 42 characters per line (a CJK line is roughly half that in characters); rolling upward, never re-wrapping text above the active line.
- Style the mutable tail differently (lower contrast or italic for Latin scripts) and switch to full contrast on commit; do not animate the switch.
- Show source and translation as separate rows or panels, labeled by language; allow either to be hidden.
- Cap display speed per language; if text arrives faster than readable, let it queue briefly rather than jump.
- Controls: target language, font size, high-contrast theme, caption position, pause and resume, clear transcript.
- Accessibility: a polite live region that announces committed text only (announcing partials floods screen readers); respect reduced motion; support right-to-left scripts and per-language fonts.
- Show connection state ("reconnecting", "captions only") in plain words, and keep captions visible during a short outage.
- Saved sessions: transcript by turn, separate source and translated audio tracks, replay with timestamps, expiring share links that can be revoked.

---

## 11. Wire Protocol (WebSocket)

Text frames carry JSON control and events; binary frames carry audio. Authenticate with a single-use ticket (valid about 30 seconds) issued by an authenticated HTTP call and bound to the session id; never put provider keys in the browser.

| Direction | Message | Key fields |
|---|---|---|
| C to S | `session.open` | ticket, source language, target languages, mode, glossary id |
| S to C | `session.ready` | session id, accepted languages, audio format, limits |
| C to S | binary audio | 4-byte sequence number + PCM16 payload |
| S to C | `audio.ack` | highest contiguous sequence received |
| S to C | `caption.update` | segment id, revision, language, text, stable_length, is_final |
| S to C | `speech.chunk` | segment id, speech sequence, sample rate, encoded payload (binary follows) |
| C to S | `control.switch_speaker` / `control.pause` | speaker side, language pair |
| C to S | `session.resume` | last received event id, last sent audio sequence |
| S to C | `session.notice` | code (degraded, quota, reconnecting), human text |
| C to S | `session.close` | reason; server flushes finals, replies `session.closed` with usage |
| both | `ping` / `pong` | every 15-20 s |

Conventions: events are idempotent by `(segment id, revision)`; the client ignores lower revisions; `is_final` is terminal per segment; errors use stable machine codes plus text; limit one `session.open` per socket; enforce per-session duration and memory caps server-side.

---

## 12. Evaluation

| Dimension | Metric | Notes |
|---|---|---|
| Latency | Ear-voice span p50/p95; time to first caption; commit latency | Measure from audio timestamps, per stage |
| Recognition | Word error rate (character error rate for unsegmented scripts) | Report per accent, noise level, domain |
| Translation | chrF or BLEU against references; a learned metric such as COMET-style scoring | Learned metrics rank systems better; check on a human-rated sample, never rely on one number |
| Stability | Revision rate (revisions per segment), normalized erasure (characters erased per character committed), flicker events per minute | Trade against latency on a frontier plot |
| Terminology | Glossary term hit rate | Critical for names, products, numbers |
| Speech | Backlog seconds, overrun count, human naturalness rating | Sample listening test |
| Reliability | Reconnect success rate, gap length, dropped-segment count | Chaos test with forced disconnects |

Method: build a fixed test set with real-speed audio across at least accents, noise, and domain jargon; replay it at real time through the full stack; compare configurations (k, N, hangover) on a latency-versus-quality-versus-stability chart, then set gates for regression runs. Sample human review on short clips with a rubric: meaning preserved, numbers correct, readable, acceptable delay. Report confidence intervals; small sets mislead.

---

## 13. Privacy and Security

- Tell the speaker and listeners when audio leaves the device and to which processor; get consent before recording or voice cloning; respect local recording-consent law.
- Provider credentials live on the server only; browsers get short-lived tickets.
- Retain audio and transcripts only as long as the feature needs; give users delete controls; make deletion cascade to share links and derived tracks.
- Share links use unguessable tokens, expire, snapshot only the chosen record, strip device and trace data, and are revocable.
- Logs hold ids, timings, and codes, never audio or transcript text by default; redact when debug capture is enabled and time-limit it.
- Do not claim simulated output is translation: demo modes must be labeled, and failures must surface as errors rather than fabricated results.
- Treat transcripts and glossary content as untrusted data if they are later fed to an LLM (see `structured-tool-guardrails.md`).

---

## 14. Build Order

1. Single language pair, captions only, file input at real time, fixed stage timestamps.
2. Add VAD tuning and the commit model; plot latency against erasure.
3. Add reconnect with ring-buffer replay and the degrade ladder.
4. Add synthesis, queueing, and ducking; test with headphones and with speakers.
5. Add multi-target fan-out limits, history, and replay.
6. Add the evaluation harness and regression gates before widening language coverage.
