# Fine-Tuning Language Models Locally

Use this to change model weights: supervised fine-tuning, LoRA, or QLoRA on the user's hardware.

---

## 1. Check That Training Is the Answer

| Need | Try first |
|---|---|
| Facts that change, or answers with sources | Retrieval (`rag-retrieval-patterns.md`) |
| A fixed output format | Schema enforcement (`structured-tool-guardrails.md`) |
| A better instruction | Prompt plus evals (`evals-prompt-engineering.md`) |
| Consistent style, a narrow task, or lower cost on a small model | Fine-tuning |

Build the evaluation set before the training set, and record the base model's score on it. Without that number an improvement cannot be shown.

## 2. Data

- Record source, licence, language, version, and personal data. Remove what you may not use.
- Split by conversation, customer, or time. Deduplicate across splits, including near duplicates.
- Mark synthetic examples and review them by hand. Training on unreviewed model output repeats its mistakes.
- Print several examples **after** the tokenizer and chat template. Confirm roles, special tokens, the end-of-turn token, and that loss covers only the assistant's tokens.
- Check the length distribution. Truncation removes the end of the example, which is often the answer.

## 3. Fit the Hardware

Inventory GPU, driver, compute backend, VRAM, RAM, disk, and library versions. Then run a smoke test on a few steps: load, forward, backward, save, reload, generate. Record peak memory and seconds per step, and use those to estimate the full run.

If memory runs out, change one setting at a time: batch size with accumulation, sequence length, gradient checkpointing, then 4-bit loading. Each can affect results. Support for quantized inference does not imply support for quantized training.

Ask before downloading large models, renting GPUs, or starting long jobs. A local run may still download data or send logs; list the network calls.

## 4. Run

- Save config, base model revision, tokenizer and template, data hash, seed, and library lock with every run.
- Write checkpoints to a separate folder. Never write over the base model or the source data.
- Evaluate during training. Falling training loss with rising validation loss means stop.
- For a true resume, restore optimizer, scheduler, scaler, RNG, and data position.
- Preference tuning and distillation need rights to the teacher's output and a reason that supervised tuning did not work.

## 5. Evaluate & Export

Compare base and tuned models on the same holdout with the same decoding settings: the target task, format or tool validity, refusals, and a few unrelated tasks to catch lost ability.

An adapter works only with the base revision it was trained on; store that identity with it. Merging, quantizing, and converting each change the artifact, so repeat a short evaluation after every step, in the runtime that will serve it.

## 6. Report

State which run finished, on what hardware, with which scores against the base, and how to load the result. A prepared pipeline that has not run is a pipeline, not a trained model.
