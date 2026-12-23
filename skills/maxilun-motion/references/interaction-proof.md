# Interaction proof

Start with one observable change. Record the trigger, previous state, immediate feedback, final state, interruption and keyboard equivalent. Preserve the same action and outcome with motion reduced. Use the host's timing tokens. For a new control, try an 80 ms press and 160 ms release, then check the result at normal playback speed. A release can reverse from the current position. A pending request has its own lifetime.

## Save a draft

For a plain-text submit button, import `bindDraftSave` from `assets/draft-save.js`. Pass a form with a native submit button and a persistent status region plus a persistence function. Localize the sample strings, reject failed responses, and call the returned cleanup function on unmount. Keep the button label accessible throughout.

- Use a native submit button. Give the pointer a pressed state and keyboard focus a visible ring. Clear a custom press on pointer cancellation, loss of capture, blur and release outside. Submit on the native submit event only.
- Announce pending through a persistent status region, keep focus stable, prevent duplicate submissions and keep the user's edits. Only the latest matching request may update the displayed result. Never infer success from an animation ending.
- On failure, show the recovery action next to the problem. Restore focus to the invalid field for a validation error. For a network retry keep the draft and the same submission identity when supported. On success announce the saved state. Changes made during the request must remain dirty.
- Replay with a slow response, double activation, failure then retry, and an older response arriving last. Assert request count, visible text, focus and draft values after each action. With reduced motion, keep status text and skip displacement. Capture the intermediate state as well as the end.

## Browse or inspect

- A hover preview needs a focus path and a touch path. Keep the trigger available, allow Escape to close and restore focus. For drag operations offer buttons or keyboard steps. Cancel must restore the previous selection.
- For scroll choreography, identify what the viewport reveals and why. Make content readable before hydration, after deep linking and with scripting disabled. Test scrolling in reverse and changing motion preferences mid-transition. Stop observers and frame work on unmount.
- Verify at phone, tablet and laptop widths with long localized labels. Test enlarged text, narrow reflow and a hardware keyboard. Record the first clipped item, obscured focus or unreachable action. Do not infer touch usability or frame rate from screenshots.

## Interactive model

Use `assets/starter-r3f-scene.jsx` with a reviewed local GLB, descriptive label and matching poster. Supply React, Three, Fiber and Drei through the consuming app. Inspect the orbit from the front, side and back. Check pause, keyboard rotation, reset and manual operation under reduced motion. Compare frames after settling. Test hidden tabs, a missing file and context loss. Measure the drawing buffer against CSS size before and after sustained slowdown. Report the browser, device, frame sample and whether rendering was software accelerated.
