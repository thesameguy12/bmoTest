# Gemini prompts for BMO's face frames

**How to keep the frames consistent:** generate `idle.png` first. For every other frame, start a
new message in the same chat, **attach `idle.png`**, and paste the "edit" prompt for that frame.
Editing the base image keeps the eye positions, sizes and colours the same, so the frames don't
jump around when the animation plays. If a result drifts (wrong colour, extra details, a moved face), regenerate it.

After saving, make sure each file is exactly the same size as `idle.png` (e.g. 1600x1000) and that the
background colour really is `#6FCFAC`. The app fills the edges of the screen with that colour.

---

## 1. Base image (`idle.png`): generate this first

```
Create a flat, minimalist digital face that fills a small robot's LCD screen.
Canvas: 16:10 landscape, solid flat background color #6FCFAC (mint green), no gradient, no texture,
no border, no screen bezel, no body, no shadows, no text, no watermark.
The face is drawn only in solid dark teal #14322D, as simple vector shapes with clean, crisp edges:
- Two eyes: small solid filled circles, each about 9% of the image height in diameter,
  placed at 38% from the top, at 33% and 67% of the width.
- Mouth: one thin, gently curved smile line (stroke about 1.5% of the image height),
  centered horizontally, about 20% of the image width wide, at 58% from the top.
No nose, no eyebrows, no cheeks, no highlights in the eyes. Calm, friendly, content expression.
Style: flat 2D vector icon, perfectly centered, symmetrical, lots of empty space.
```

## 2. Edit prompts (attach `idle.png` each time)

Start every edit with this line, then add the line for the frame:

```
Edit this image. Keep EVERYTHING identical: same canvas size, same exact background color #6FCFAC,
same face color #14322D, same positions, same line thickness, same flat vector style. Only change:
```

| File | Add after the line above |
|---|---|
| `blink_half.png` | the eyes are half closed: show only the bottom half of each eye circle, cut by a straight horizontal edge, like eyelids halfway down. Mouth unchanged. |
| `blink_closed.png` | the eyes are fully closed: each eye becomes a short straight horizontal line, the same width as the eye circle, with the same stroke thickness as the mouth. Mouth unchanged. |
| `look_left.png` | both eyes shifted left by about 3.5% of the image width (looking to the viewer's left). Mouth moves left by half that amount. Nothing else changes. |
| `look_right.png` | both eyes shifted right by about 3.5% of the image width (looking to the viewer's right). Mouth moves right by half that amount. Nothing else changes. |
| `look_up.png` | both eyes shifted up by about 4% of the image height and slightly right, as if daydreaming. The mouth becomes a smaller, half-width soft smile. |
| `smile_big.png` | the eyes become happy upside-down "U" arcs (like ^ ^), same stroke as the mouth. The mouth becomes a wide open grin: a filled half-ellipse with its flat side on top, same width as before. |
| `hum_1.png` | the eyes become happy upside-down "U" arcs (^ ^). The mouth becomes a small filled circle (an "o", about 5% of the image height). One small eighth music note in #14322D floats at the upper right, at 80% width and 28% height. |
| `hum_2.png` | identical to the hum frame described before, but the music note is 5% of the image height higher. (Attach hum_1.png instead of idle.png for this one.) |
| `bored.png` | the eyes are half closed (bottom half of each circle visible) and shifted 2.5% of the width to the left. The mouth is a short straight horizontal line, about two thirds of the smile's width. |
| `curious.png` | the right eye is noticeably bigger (about 35% larger circle), the left eye stays the same size. The mouth becomes a smaller, half-width soft smile. |
| `sleepy.png` | the eyes are mostly closed, droopy: only the bottom third of each eye circle is visible, cut by a straight horizontal edge. The mouth is a short straight horizontal line. |
| `yawn_1.png` | the eyes are closed (short straight horizontal lines). The mouth is a big tall filled oval, a wide yawn, about 10% of the width wide and 17% of the height tall. |
| `yawn_2.png` | the eyes are mostly closed and droopy (only the bottom third of each circle visible). The mouth is a small filled circle "o". |

### Other states (same edit header)

| File | Change |
|---|---|
| `listening_1.png` | eyes about 30% larger, attentive. Mouth is a small filled circle "o". |
| `listening_2.png` | same as listening_1 but eyes very slightly smaller (blends into a gentle pulse). |
| `thinking_1.png` | a pondering "hmm" face: both eyes shifted up by 4% of the image height and left by 3% of the width (looking up-left). The smile is replaced by a short straight line pushed to the right side of where the mouth was, tilted slightly upward to the right, about 8% of the width long. |
| `thinking_2.png` | same as thinking_1, but the eyes look up-right instead (shifted up 4% of the height and right 3% of the width). The mouth stays exactly the same. (Attach thinking_1.png for this one.) |
| `thinking_3.png` | same as thinking_1, but the eyes are centered horizontally (still shifted up 4%), and the right eye is squinting: only the bottom half of its circle is visible, cut by a straight horizontal edge. The left eye stays a full circle. Mouth unchanged. (Attach thinking_1.png for this one.) |
| `talking_1.png` | mouth is a filled open oval, 20% of the width wide, 12% of the height tall. |
| `talking_2.png` | mouth is a nearly closed flat filled oval, 4% of the height tall. |
| `dancing_1.png` | happy ^ ^ eyes, open grin; two music notes at the upper left and upper right. |
| `dancing_2.png` | same as dancing_1 but the whole face is 4% of the height lower and the notes are slightly higher. |
| `happy_1.png` / `happy_2.png` | happy ^ ^ eyes, wide smile; the second frame has the smile slightly wider. |
| `surprised_1.png` / `surprised_2.png` | eyes 35% larger, mouth a small filled circle; the second frame has the mouth circle slightly bigger. |
| `wink_1.png` / `wink_2.png` | left eye open, right eye a closed straight line, a crooked smile; the second frame is the same with a slightly bigger smile. |

## Tips

- Gemini sometimes adds a phone frame, shading or a glossy look. Add "flat, no 3D, no device, no shading" to the prompt if it does.
- If it won't follow the exact background color, fix it afterwards: open the image in any paint program and flood-fill the background with `#6FCFAC`.
- To tune how long each frame is shown, edit the frame lists in `config.py` -> `IDLE_ANIMS` (repeat a frame to hold it longer).
