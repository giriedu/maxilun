# Living Character and Living Screen (Web)

How to build a product people remember because something in it is alive. Read this before drawing. It does not contain a character to copy: a character that appears in two products belongs to neither.

---

## 1. What Makes It Work

Four things carry a screen like this. Animation is the last of them.

1. **One idea from the product's own world.** The character is an object the user already handles: a clothes peg for a laundry app, a stamp for a queue app. If it could be moved to another product without anyone noticing, start again.
2. **It shows the product's state.** The peg panics because rain is thirty minutes away, not because three seconds have passed. Someone who only looks at the picture should be able to guess the headline.
3. **The user touches the thing itself.** Pull the rope, drag the sun, tap the towel. The main control is part of the scene, and the scene answers at once.
4. **A quiet frame.** One plain ground, one type family, few words. All colour and movement belong to the scene and its objects.

Blobs, robots, sparkles, and animals with big heads are where everyone lands first. Reject the first three ideas.

---

## 2. Choose the Character

List ten objects from `world.json` that the user physically handles. For each, answer:

| Question | A good answer |
| --- | --- |
| Which part becomes the eyes? | A place that already comes in a pair or already looks like a face |
| Which part moves by itself? | A hinge, spring, lid, flame, or liquid. That is how it speaks and reacts. |
| Where does it live on the screen? | On something the product draws anyway: a rope, a shelf, the edge of a list |
| How does it sleep? | A pose, not "zzz" |
| Can you draw it with one outline and two colours? | Yes, and it reads at 24 px |

Then write three lines and show them to the user before coding when the choice is open: what it is, why this product, how it reacts to the most important state.

---

## 3. Map Moods to States

Write the table before the code. Every mood has a cause in the data or in something the user did.

| Product state | Mood | Body | Words (at most ten) |
| --- | --- | --- | --- |
| Not started | asleep | hangs from the rope, sways slowly | none |
| Nothing ready | attentive | follows the pointer | "09.20. Masih netes semua." |
| Some ready | pleased | opens a little, eyes on the ready item | "Seragam sudah ringan." |
| Deadline near | worried | small pupils, trembling | "Langitnya gelap. Angkat sekarang!" |
| Failed | sorry | eyelids half down, still | "Yah, telanjur basah." |

- The words say something true and specific: a time, a name, a count. A greeting that fits every day says nothing.
- The same fact also stands in the page's own text. The character is `aria-hidden`; its words go in an `aria-live="polite"` element.
- In payment, privacy, health, and error flows it stands still or stays away.

---

## 4. Build It

`assets/living-character.js` has no dependencies. It gives springs, stretch that keeps volume, landing, blinking, gaze, moods, and travel between screens. You write `draw`.

```js
const actor = createCharacter({
  canvas, size: 96,
  channels: { jaw: 0, lid: 0, worry: 0 },
  moods: { asleep: { lid: 1 }, worried: { worry: 1 } },
  draw(ctx, pose) { /* origin at the feet; pose.jaw, pose.lid, pose.gazeX, pose.blink ... */ },
});
actor.mood('asleep');
actor.stand(document.querySelector('#perch'));
```

- **Travel, do not cut.** On a screen change call `stand()` with the next perch. The same character walks there; nothing fades out and in.
- **One dial per idea.** Draw every part from the dials, so any mood can blend into any other halfway.
- **Eyes first.** Gaze and blinking do more than bouncing. When something happens, it looks there before anything else moves.
- **Give material behaviour to things, not to boxes.** Cloth lags at the hem and swings less when wet; a rope sags toward its load; liquid tilts late. Buttons and text stay still.
- **Draw objects once** to small canvases and move the copies. Bake effects such as wetness into that copy; stacking half-transparent strips leaves stripes.
- **Photographs beat drawings when you have them.** Real cut-out objects (transparent WebP, same light direction, a contact shadow) are fine as scene objects. Use the client's photographs or licensed ones, and say where each came from.

### The opening

An opening earns its place when the user does something in it and the first screen grows out of it: the rope that was pulled is the rope the laundry hangs on. Always include a plain button that does the same thing, skip it for returning users, and keep the page usable without it.

---

## 5. Before Calling It Done

1. Take screenshots of every mood, not only the pretty one, at phone and desktop width. Does the character cover a word or a button?
2. Run `design_engine.py gate` once for the opening and once per inner screen (`--click "<selector>"`). Canvas drawings are invisible to it: your eyes are the only check for those.
3. Turn on reduced motion. Every state must still be reachable and readable, with nothing looping.
4. Use only the keyboard. Every object that can be tapped is a real `button` or `input` over the drawing, with a name that includes its state.
5. Hide the tab and return after a minute: no jump, no burst of movement.
6. Test on a real mid-range phone. A desktop browser's frame rate proves nothing about it; say so if you could not test.
7. Cover the character. The screen must still answer the user's question.

---

## 6. When a User Sends a Site They Admire

Name what it does, not what it looks like: "the character reacts to the time of day", "each tile has its own object". Take those decisions. Leave its character, palette, wording, layout, and the particular combination of them alone, and tell the user which of the two you took.
