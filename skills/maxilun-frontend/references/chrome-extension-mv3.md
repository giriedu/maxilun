# Chrome Extension (Manifest V3): Architecture, Build, Review & Security

Design, build, test, and ship a Manifest V3 browser extension, including a Vite-based setup with hot module replacement. Not a Next.js topic: extensions have no server rendering, no routing, and an execution model closer to a set of cooperating workers. Platform limits below change between Chrome releases; confirm numbers against the current extension docs before putting them in a design review.

---

## 1. Execution Contexts

| Context | Lifetime | DOM | Extension APIs | Notes |
|---|---|---|---|---|
| Service worker | Event-driven, killed when idle | None | All | The only always-registered coordinator; holds no durable memory |
| Popup | Destroyed when it loses focus | Yes | All | Short interactions only |
| Side panel | Persists while open | Yes | All | Longer workflows, reading alongside a page |
| Options page | While tab open | Yes | All | Settings, onboarding |
| Content script (isolated world) | Page lifetime | Shared DOM, private JS scope | Limited (runtime messaging, storage) | Page CSP applies to its network calls |
| Page script (main world) | Page lifetime | Shared | None | Only injected when the page's own JS objects must be touched |
| Offscreen document | One per extension, on demand | Hidden | Runtime messaging only | Parsing, audio, canvas work the worker cannot do |

Pick the context from the job: act on a visited page, content script; background reaction to browser events, service worker; user-driven UI, popup or side panel; DOM-only computation in the background, offscreen document.

---

## 2. Manifest Design

Required: `manifest_version: 3`, `name`, `version` (dot-separated integers, strictly increasing per upload), `description`, and icons at 16, 48, and 128 px.

| Field | Decision rule |
|---|---|
| `permissions` | Only API permissions the code calls today; start from `activeTab` + `scripting` + `storage` |
| `optional_permissions` | Anything a feature needs only after the user opts in |
| `host_permissions` | Exact origins; avoid all-URLs patterns; move rarely needed hosts to optional |
| `background.service_worker` | One file, `type: "module"` when using imports |
| `content_scripts` | Static entries for known URL patterns; use `run_at` deliberately; programmatic injection for user-triggered cases |
| `action` | Popup or click-only behavior; badge for state |
| `side_panel.default_path` | Requires the side-panel permission |
| `web_accessible_resources` | List per file and per `matches`; every entry is a fingerprinting and attack surface |
| `content_security_policy` | Leave the default; it blocks inline script and remote script by design |
| `commands`, `omnibox`, `devtools_page` | Declare only if shipped |

Generate the manifest from a typed source (a function returning an object) when versions, dev labels, or browser targets differ; keep the version in one place (`package.json`).

---

## 3. Service Worker Lifecycle Pitfalls

The worker stops after roughly 30 seconds without work, and a single task is capped near five minutes. Events, extension API calls, active fetches, and some socket traffic reset the idle timer; timers and open promises do not survive.

1. **Register every listener synchronously at module top level.** A listener added inside a callback or after an `await` misses the event that woke the worker.
2. **No durable globals.** Anything needed after a restart goes to `storage.session` (survives worker restarts, not browser restarts) or `storage.local`. Rehydrate lazily on first use.
3. **No long timers.** Use the alarms API (minimum period about 30 seconds) instead of `setTimeout`/`setInterval` for anything beyond a few seconds.
4. **Async message handlers must return the literal `true`** (or return a promise where the platform supports it) or the channel closes before the reply. Wrap handlers once in a helper that always answers, including errors.
5. **No `window`, `localStorage`, or DOM parsers.** Use an offscreen document for DOM work.
6. **Install and update paths**: do migrations and one-time setup in the install event keyed on reason and previous version; do not assume it runs every startup.
7. **Do not keep the worker alive artificially** unless a measured need exists; prefer designs that tolerate restarts.
8. **Opening DevTools on the worker prevents termination**, masking bugs. Test termination with DevTools closed.

---

## 4. Messaging

| Need | Mechanism |
|---|---|
| One request, one reply, any extension context to worker | runtime one-shot message |
| Worker to a specific tab's content script | tab-addressed message (worker must know the tab id) |
| Streaming progress, long operation, push to a panel | long-lived port; handle disconnect and reconnect |
| Page script to content script | window post-message bridge with origin and source checks plus a private channel token |
| Settings broadcast | storage change events fan out to every context with no messaging |

Design a typed protocol: a discriminated union of message types, one dispatcher, validated payloads at the receiving end (never trust the sender object's contents; check sender id and, for content scripts, the frame origin). Return a structured result `{ok, data | error}` rather than throwing across the channel. Handle the two classic errors: "receiving end does not exist" (target not injected yet, or tab navigated) and "message port closed" (missing reply).

---

## 5. Content Scripts

- Default to the isolated world. Use the main world only to read or patch page JavaScript objects; it has no extension APIs and must talk through the bridge.
- Single-page apps change the URL without a load event: watch history changes or observe DOM mutations with a disconnectable observer; make injection idempotent by marking the root node.
- Mount UI in a shadow root so page CSS cannot restyle it and your CSS cannot leak.
- After an extension update the old script stays in open tabs with a dead runtime. Detect an invalid context before every runtime call, tear down listeners, and show a refresh prompt.
- Network from a content script follows the page's CSP and CORS. Relay through the worker with an allowlist of endpoints and methods; the worker holds credentials, the content script never does.
- Clean up observers, timers, and event listeners on teardown to avoid per-tab memory growth.

---

## 6. Storage

| Area | Quota (verify) | Use |
|---|---|---|
| local | about 10 MB (more with the unlimited permission) | Caches, tokens, large state |
| sync | about 100 KB total, 8 KB per item, write-rate limited | Small preferences only |
| session | about 10 MB, memory only | Worker rehydration state |

Wrap access in one typed module with defaults and schema versioning; migrate in the update path. Subscribe to change events instead of polling. Never put secrets in sync storage; treat local storage as readable by other extension contexts, not as a vault.

---

## 7. Permissions Minimization

1. Begin with temporary grants from a user gesture (`activeTab`) instead of standing host access.
2. Request extra access at the moment of need through the optional-permission flow; handle denial by degrading the feature.
3. Narrow origins to the exact hosts the feature touches; avoid permissions that trigger heavy install warnings (broad hosts, full tab and history access, cookies) unless the single purpose depends on them.
4. Remove a permission from the manifest in the same change that removes the last call using it.
5. Keep a table in the repo: permission, code location that needs it, user-facing justification. It doubles as the store justification text.
6. Request-modification features use the declarative network rules API; blocking web-request handlers no longer exist in MV3.

---

## 8. Side Panel and Other UI

- Side panel: enable per-tab or globally; open from a user gesture only; pick it for tasks that outlive one click (reading assistants, note-taking, multi-step flows). Configure click-to-open behavior once at install.
- Popup: fixed-width body, state restored from storage on open, no work that must finish after it closes (hand off to the worker).
- Keep UI frameworks out of the content script unless the bundle size is justified; the popup and panel are normal web apps and can use the usual component stack.
- Accessibility rules from the web apply: focus management on open, keyboard shortcuts via the commands declaration, readable contrast in both light and dark browser themes.

---

## 9. Vite and CRXJS Setup

CRXJS is a Vite plugin that reads the manifest and builds every entry it names, with real HMR for extension pages and content scripts.

1. Scaffold or add the plugin to a Vite project; pass the manifest (static JSON or a typed generator) to the plugin in the Vite config next to the framework plugin.
2. Reference source files directly in the manifest (HTML entry points, content script modules, worker module); the plugin rewrites them for output.
3. Add the plugin's client type declarations so dynamic-script import suffixes type-check.
4. Run the dev server, load the output folder once as an unpacked extension, and keep editing: pages and content scripts update without reload, the service worker triggers an extension reload, main-world scripts get no HMR.
5. For programmatic injection, import the script with the plugin's script suffix to get the built path to pass to the scripting API.

| Symptom | Likely cause and fix |
|---|---|
| HMR socket connecting to an undefined port | Dev server and HMR ports differ; set the same fixed port and strict-port |
| Warning about an old manifest version | Manifest read as version 2; set `manifest_version: 3` |
| Content script silent on local files | User must enable file-URL access for the extension in the browser |
| New utility CSS classes missing in the content script | Restart the dev server; confirm CSS injection is enabled |
| HMR dead after a browser update | Upgrade the plugin; it tracks browser changes |

Production: build to a folder, zip its contents (manifest at the zip root), disable module preloading if the store flags injected inline script, and confirm the artifact contains no dev-server code. Alternatives exist with conventions and cross-browser helpers built in; choose the thin plugin when you want raw platform APIs and the best content-script HMR.

---

## 10. Testing

- **Unit**: isolate pure logic (protocol dispatch, storage migrations, parsers) and inject a thin fake of the extension API.
- **Termination test**: stop the worker mid-flow (through the worker internals page or the browser debugging protocol) and verify state rehydrates and the next event works.
- **End to end**: launch Chromium with a persistent profile and the extension loaded through the load-extension flags, drive a fixture page, assert on content-script effects and popup state; headed or the new headless mode is required for extensions.
- **Update test**: install version N, open a page, install N+1, verify orphan handling and migration.
- **Permission test**: grant and deny each optional permission and check the feature's fallback.
- Run each context's DevTools console once per release; unhandled rejections in the worker are silent in the UI.

---

## 11. Security

1. **No remote code.** No `eval`, `new Function`, or script fetched at runtime; bundle everything. Dynamic behavior comes from data (configuration JSON), never executable text. If a template engine needs eval, confine it to a sandboxed page.
2. **Default CSP stays.** Do not add unsafe directives; third-party scripts loaded by URL are not allowed.
3. **Host permissions are blast radius.** A compromised extension acts as the user on every granted origin; size them accordingly.
4. **Validate every message** from content scripts and web pages; the page can forge anything it can post. Authenticate the bridge with a per-session token and check `event.source` and origin.
5. **Output encoding**: never inject page-derived or API-derived strings with innerHTML; use text nodes or a sanitizer.
6. **Web-accessible resources** only for files a page truly must load, scoped to specific origins.
7. **Secrets**: keep API keys server-side behind your own backend; use the identity API or an OAuth flow with PKCE rather than embedding client secrets.
8. **Supply chain**: pin dependencies, review the bundle diff on each release, enable 2-step verification on the store account.

---

## 12. Store Review Checklist

- Single purpose stated in one sentence and reflected in the listing; features all serve it.
- Every declared permission is used; each has a plain-language justification in the dashboard; hosts are narrow.
- No remote code, no obfuscation (minified is acceptable), no dynamic code string execution.
- Privacy policy URL present whenever user data, tabs, history, cookies, or identity are touched; its content matches real behavior, including network calls. A short no-data statement is still worthwhile.
- Listing assets: icon, 1-5 screenshots at the required sizes, short description within its character limit, accurate category; no competitor names or keyword stuffing.
- Behavior matches the description; no hidden features or undisclosed requests.
- Version bumped above the live one; update path tested; staged rollout for risky changes.
- Tested on the stable channel, not only a development build.
- Common rejection causes to pre-empt: excess permissions, missing or mismatched privacy policy, multi-purpose bundles, remote code, deceptive copy.
