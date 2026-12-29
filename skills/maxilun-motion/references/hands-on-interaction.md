# Hands-On Interaction and Micro-Interactions

For screens people operate, not only read: lessons, simulators, calculators, configurators, onboarding, product pages that let you try the product. Runtime: `assets/touch-kit.js`.

---

## 1. Give Them the Thing, Not a Description of It

Ask first: **what could the visitor do here with their hands that would convince or teach them?** Put that at the top of the page, working, before any claim about it. An answer sheet beats a paragraph about "interactive exercises". A slider that moves the real price beats a price table.

| Product | Weak | Hands-on |
| --- | --- | --- |
| Fractions lesson | Four buttons with a circle picture | Cut the food, put slices on a plate, watch 4/8 become 1/2 |
| Tent rental | "Berbagai ukuran tersedia" | Drag tents onto the yard and see if they fit |
| Savings cooperative | Interest table | Stack this month's deposits and see the year |

Pick the object from the product's world (`world.json`). Moving a generic card is not hands-on.

---

## 2. The Loop

Every mission runs through the same seven steps. If one is missing, the user feels it.

1. **Ask.** One sentence, from someone, with a goal: "Aku minta setengahnya." Not "Seret potongan ke piring."
2. **Show the gesture** only when nobody has touched anything for a second or two, and stop at the first touch (`kit.hint`).
3. **Lift.** The object answers in the same frame: it rises, its shadow grows, it leans with the speed of the hand.
4. **Consequence while moving.** A number, a second view, or a neighbour changes *during* the drag, before the drop. This is where people learn; do not save it for the end.
5. **Near.** Close to the goal it pulls gently, and the words say what is missing: "Baru 3/8. Kurang sepotong lagi."
6. **Settle.** It lands with weight, neighbours feel it, then half a second of nothing.
7. **Name it.** Only now the term or the result: "4/8 dan 1/2 sama banyaknya." People remember names for things they have just done.

### Wrong answers

A wrong answer is the best moment on the page. Name the mistake that was made, show it on the object, and offer one way on. "Sudah 4, tapi yang bergoyang lebih besar" teaches; "Salah, coba lagi" does not. For each task, list the two or three usual mistakes before coding and write a line for each. Never shake the whole screen and never take points away for trying.

---

## 3. Micro-Interactions: One Meaning Each

Go through the controls and fill in this table. A row you cannot fill needs no animation.

| Moment | What the user needs to know | Answer | Length |
| --- | --- | --- | --- |
| Finger down | "it felt me" | moves toward the surface | under 100 ms |
| Toggle | which state now | the drawing changes, not only its colour | 150-250 ms |
| Value changed | that it changed, and to what | old out, new in, at the same place | 200 ms |
| Item moved | where it went | it travels there | spring, 300-500 ms |
| Accepted | it is done | something from the world: a stamp, a latch, a lid | under 300 ms |
| Not possible | why | the obstacle reacts, plus words | 200 ms |
| Next task | the old one is finished | old leaves in one direction, new arrives from another | 500 ms together |

- **Use the product's own materials.** Crumbs when bread is cut, a stamp when an order is paid. Confetti, sparkles, and glowing rings belong to nobody.
- **Do not give everything the same bounce.** A plate is heavy, paper is light, a knife is stiff. Give each material its own spring.
- **Everything can be interrupted.** Use springs for what the hand holds. A keyframe that has to finish first feels broken.
- **One performance at a time.** While the object settles, the text waits.
- **Sound** is off until asked for, short, and made of the material. The screen must work without it.

---

## 4. Traps That Break Real Touch

1. Never move the held element in the DOM (`append`, `insertBefore`): the browser ends the touch. Move its siblings.
2. An object inside a draggable surface: both want the finger. `kit.drag` gives it to the inner one; use `when` to switch the surface off when it has nothing to do, otherwise it swallows taps.
3. A drag ends in a click. The kit swallows that one, and only that one.
4. Set `touch-action: none` on the area that is dragged and nowhere else, or the page stops scrolling.
5. Reserve the space for messages and buttons that come later. A stage that shrinks while someone is aiming makes them miss.
6. Keep the target at least 44 px and lift the object so the finger does not cover it.

**Second way in.** Everything a drag can do is also possible with a tap and with keys, ending in the same state through the same function: slices are focusable and Enter moves them; a knife is a `slider` with arrows. After a step is done, put focus on the next action.

---

## 5. Prove It

```bash
design_engine.py feel <file-or-url> [--click "<selector>"]   # part of gate for --register showcase
```

It presses the controls and reports `dead-control`, `no-press`, `no-focus`, `mouse-only`, `loops-when-calm`, and `restless`. It cannot drag, and it cannot tell whether an answer is the right one. So also script the whole task in a browser: once right, once with each usual mistake, once with keys only, once with reduced motion. Take a screenshot in the *middle* of a drag. Then use it on a real phone; if you could not, say so.
