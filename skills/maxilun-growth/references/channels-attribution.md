# Channel Playbooks & Attribution Measurement

Execution blueprints for repeatable distribution channels plus deterministic tracking specs.

---

## 1. Channel Selection & Unit Economics

Before funding any channel, establish explicit economic guardrails:
- **Payback & Ratio Targets**: Track `CAC`, `LTV:CAC`, `CAC payback months`, and marginal `ROAS` per channel rather than blended averages that hide money-losing campaigns.
- **Lifecycle Email Sequences**:
  - *Onboarding (Days 0, 2, 5, 10)*: Triggered by actual behavioral state (skip "how to create your first project" if the user already created one). One goal and one link per email.
  - *Trial Conversion*: Highlight observed usage achieved during the trial plus what happens to data when the trial ends.
  - *Deliverability Floor*: Authenticate `SPF`, `DKIM`, and `DMARC`, honor one-click unsubscribe (`List-Unsubscribe`), and sunset unengaged recipients after 90 days of zero opens/clicks.
- **Paid Acquisition (Search & Paid Social)**:
  - Separate high-intent search capture (exact/phrase problem queries → dedicated solution landing pages) from paid social demand creation (hook-led demos & teardowns → low-friction lead magnet or interactive sandbox).
  - Test creative angles (pain mechanism, live product demo, before/after workflow) before micro-tweaking bidding algorithms.
- **Organic Social, Community & Referral Loops**:
  - Build repeatable content pillars from real engineering/product artifacts (teardowns, templates, benchmarks, changelogs).
  - Design **double-sided referrals** only where natural product sharing already exists (shared reports, embeds, team invites) and tie rewards to verified activation, not bare signups.

---

## 2. Canonical UTM & Event Tracking Specification

Dirty UTMs destroy attribution. Enforce one lowercase, hyphen-separated taxonomy across every campaign:

| Parameter | Rule & Allowed Pattern | Example |
|---|---|---|
| `utm_source` | Exact platform or partner name (`lowercase`) | `google`, `linkedin`, `newsletter`, `partner-acme` |
| `utm_medium` | Channel class from closed enum (`cpc`, `paid-social`, `organic-social`, `email`, `referral`, `partner`, `qr`) | `cpc`, `email` |
| `utm_campaign` | `<quarter>-<initiative>-<geo/segment>` | `2026q4-cbt-launch-id` |
| `utm_content` | Specific creative variant or placement | `demo-split-v2`, `footer-cta` |
| `utm_term` | Paid search keyword or audience segment | `school-exam-platform` |

### Core Funnel Event Schema (`snake_case`, zero raw PII)
| Event Name | Trigger | Required Properties |
|---|---|---|
| `landing_viewed` | First-fold render of acquisition page | `page_slug`, `utm_source`, `utm_medium`, `utm_campaign`, `referrer_host` |
| `signup_started` | User focuses/submits first signup step | `entry_cta`, `plan_selected` |
| `signup_completed` | Account persisted server-side | `auth_method`, `plan_selected` |
| `workspace_activated` | User completes the core "Aha" job | `activation_action`, `seconds_since_signup` |
| `checkout_completed` | Payment webhook confirmed server-side | `plan_tier`, `billing_interval`, `currency`, `amount_minor` |

Never attach raw email addresses, phone numbers, or national IDs to client-side analytics payloads; map users through opaque hashed/surrogate IDs and verify consent/privacy boundaries (`maxilun-sentinel`).
