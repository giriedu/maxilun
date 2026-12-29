# Roadmaps, SOPs & Handover Documents

Use this for documents that direct people rather than code. Service runbooks and ADRs are in `runbooks-adr.md`; feature specifications in `prd-rfc-specs.md`.

---

## 1. Roadmap

Collect first: goal, current state, users, capacity, fixed dates, dependencies, decisions already made, and the existing backlog. A roadmap without capacity data is an order of work, not a schedule; say which one it is.

Write each phase as a result someone can check:

| Field | Weak | Usable |
|---|---|---|
| Outcome | Build the API | Operators submit reports without email |
| Evidence | API finished | 20 real reports submitted in one week |
| Depends on | Other team | SSO client registered by the identity team |
| Owner | TBD | Unassigned, needed before phase 2 |

- Put a small useful slice first. Delay heavy infrastructure until a phase needs it.
- Separate committed work, options, and experiments.
- Use relative periods or ranges when dates are not agreed. Never invent an owner, budget, or deadline.
- List open decisions with the date each becomes blocking.
- For machine learning, include data access, baseline, evaluation, and operation. For migration, include parallel run, cutover, and return.
- When the plan changes, record what changed and why.

If asked to rank features, state the criteria and the inputs. A score built on guessed numbers is a guess with decimals.

## 2. Standard Operating Procedure

Sections: purpose, scope, owner, trigger, required access and materials, steps, evidence of completion, exceptions, escalation, revision history.

- One action per step, starting with a verb, followed by the expected result.
- Put a warning before the step it concerns.
- Name roles, not people. Contacts go in one table that is easy to update.
- Write decisions as "if X, go to step N".
- Ask when a policy is unknown, or mark it `[UNCERTAIN: who can confirm]`. Do not invent approval rules or legal references.

Test it by having someone unfamiliar with the task follow it. Fix every place they stop.

## 3. Handover

The reader must be able to run the system without the author.

1. What it does, for whom, and what is out of scope.
2. State today: working, partly working, planned. Keep these apart.
3. Where things are: repository, servers, domains, accounts, scheduled jobs, vendors, and renewal dates.
4. How to start, stop, deploy, restore, and check health, with commands that were run while writing.
5. Known faults and their workarounds.
6. Open work, with the next action for each item.
7. Access to transfer. Name the vault entry; never write the secret.

Finish with a session in which the receiver performs a deploy and a restore.

## 4. Before Delivery

Check paths, links, versions, and component names against the source. Mark commands that were not executed. Run `prose_scan.py` as described in `../SKILL.md` section 5. Update the existing document instead of adding a second one that disagrees with it.
