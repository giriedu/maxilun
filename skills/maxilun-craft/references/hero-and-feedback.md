# First viewport and interaction review

## Decide what deserves the first viewport

Open the actual destination, including redirects. Capture desktop and phone at normal zoom, before scrolling. Identify the audience, the first decision, the primary action and the evidence that helps someone take it. Mark the first competing element and the first useful item pushed below the fold. Recheck with the real longest label and the mobile keyboard open.

- **Sign-in and SSO.** Treat the entry itself as the hero. Give the service a recognizable identity through its actual mark, a purposeful type hierarchy, or a composition based on a verified service detail. Preserve the trusted origin, required notices, account recovery and password-manager behavior. When users arrive from another application, use a verified destination if the application provides one. Never invent destinations, institutional seals, trust badges or activity metrics.
- **Product and marketing.** Show what the visitor can do or inspect. Choose the most convincing product view, subject or demonstration and compose the headline around it. Reserve its dimensions, set a focal point for the phone crop and make the primary action usable before animation or media loads. Remove interchangeable slogans and repeated badges.
- **Mixed audiences.** Read the first viewport aloud as the primary user. Move secondary documentation, developer tooling and repeated policy explanations to appropriate navigation or an accessible disclosure when allowed. Keep critical warnings in place. An `auth-copy-wall` warning calls for this review even when the columns align perfectly.

For generic web screen repairs and redesigns, render two structurally different options with identical content and state at 360 and 1440 px. Run `<python> "<craft-dir>/scripts/render.py" <target> --widths 360,1440 --out <variant-dir> --json` once per option. Keep separate captures. Compare the first focal point, steps to the primary action and what still identifies the service after hiding its name. Cite a visible trade-off when choosing. Skip this comparison for a review alone or a local control fix.

## Make feedback observable

Link each movement to a trigger and a change the user needs to understand. Start from the product's timing tokens. If absent, try 80–120 ms for press, 140–200 ms for release and 180–260 ms for a state handoff. Test at normal speed and interrupt halfway. Allow immediate input, preserve focus and avoid moving targets. Under reduced motion or an explicit static brief, keep feedback immediate and legible.

- On entry, let a relevant detail orient the user, such as a destination mark settling beside the service name. Keep the headline, fields and action visible from the first frame. Skip the entrance if the state transition carries the motion better.
- On focus and press, show the active field or control for keyboard and touch. On release, cancel or pointer exit, restore the appropriate state. Hover alone misses both keyboard and touch.
- For a password reveal, use an unambiguous eye change or visible text, a stable accessible name with pressed state or a changing action name, and preserve focus. Test twice with an empty field. The two modes must be distinguishable even before typing.
- On submit, preserve button width and show progress until the real result. A failed request restores the action and exposes the next step near the affected field. Test slow, rejected and retried requests with a controlled fixture. Never submit credentials to test a design.

## Collect evidence

In the Maxilun harness call `verify_ui` after the last edit and command. Set `target` to an HTML file in the workspace or the final loopback URL. Supply `sources` for a served route, `alternative` for a composition comparison, and `selector` for a safe interaction. Set `toggle` to true for password visibility. Inspect the returned captures and the first-viewport element positions. A successful run establishes only the measured checks. If the provider cannot see images, report the limits of the visual review.

The renderer uses Python Playwright. The interaction probe uses Node Playwright from the local project or `~/.maxilun/browser`. Use the bundled Chromium browser or set `MAXILUN_BROWSER_CHANNEL` to an installed channel such as `chrome` or `msedge`. Keep test assets local. The harness restricts fixture requests to read-only, same-origin loads.

For screen motion add `--require-motion` to the scan and replay the action in a browser. For a single control use the replay without requiring unrelated screen animation. Check keyboard and touch, interruption and recovery. For movement inspect the affected property and target at rest, during the transition and after settling. Repeat under reduced motion with the same content and viewport. For static feedback check the immediate visible result.

For a safe, non-submit button on an isolated loopback or local file fixture run the following from the project with Playwright available. Resolve `<craft-dir>` to the installed Craft folder. Choose a CSS selector matching exactly one visible button.

```text
node "<craft-dir>/scripts/probe-feedback.cjs" "<local-url-or-file-url>" "<selector>" [--motion] [--toggle]
```

Use `--motion` when that button should animate. Reserve `--toggle` for a password reveal button with a single empty password field. For submit, navigation or custom gestures use a controlled end-to-end test with appropriate assertions. Verify the actual outcome and meaning of the feedback separately from any pixel change.

Keep the command, exit code, target, state and observed result together. Rerun after relevant edits. A failed assertion needs a fix and new evidence. Missing, stale or wrong-target results leave the affected claim `[UNVERIFIED]`. Label fixture results separately from live observations.

In an existing Playwright test with a fresh, empty local sign-in fixture, load `scripts/check-password-toggle.cjs` from the Craft skill directory. Pass stable locators for the field and its non-submit button. Run the check in both motion preferences.

```js
const checkToggle = require(path.join(craftDir, 'scripts/check-password-toggle.cjs'))
await checkToggle(page.locator('#password'), page.locator('[data-toggle-pw]'))
```

The helper compares settled button pixels with keyboard focus held constant and checks the field type in both directions. Review the changed icon or label for meaning. Test touch, intermediate frames and pending/error handling separately. Mark any unobserved behavior `[UNVERIFIED]` and give the missing evidence.
