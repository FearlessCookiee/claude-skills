---
name: beautiful-website
description: "Design a beautiful, alive website or landing page for someone who is not a designer (therapist, coach, expert, small business) so the first mockups already feel like \"wow, that's me\" instead of a template. Collect reference images and mood in words first, show 3 truly different directions as images right in the chat, build an artistic background with an image generator and put real HTML text and buttons on top. Use when the user says \"make my website beautiful\", \"redesign\", \"I want it to look wow\", \"my site looks boring\", \"design the home page\", \"landing page design\", \"I don't like how my site looks\"."
---

# Beautiful website without hours of back-and-forth

Goal: the person sees a mockup and says "yes, that's me" within 1–2 rounds, not after three hours of corrections. Core rule: **don't design from your head.** The person's taste lives in their pictures and their words, not in the "clean modern minimalism" a model produces by default, which reads as a generic SaaS template.

Speak simply, the person is not a designer. One step, one action from them. Never put anything on the live site without their explicit "yes" to the mockup.

## Step 0. Look first yourself
- Open their current site and **their own living work**: social media, photos of their space, slides, covers, anything they made and love. The reference is them, not competitors and not "what's usual in the niche".
- Note what already exists: logo, colors, fonts, photos, copy. Don't ask what you can see.

## Step 1. Collect references (always before any mockup)
Ask for **3–10 images that make them say "wow"**. They don't have to be websites: an interior, a book cover, a card, a film still all work. Give ready search phrases so they only have to tap:
- Pinterest: "website hero illustration dreamy", "<topic> landing page aesthetic", "watercolor website design", "art nouveau web design"
- Dribbble: "therapy website", "wellness landing", "hero illustration"
- Awwwards: Sites of the Day, filtered by category
- Canva: website templates for their topic
They can send screenshots or links. For each image ask one question: "what exactly catches you here: color, light, drawing, font, feeling?"

## Step 2. Ask in words (short list)
1. What **mood** should a visitor feel in 3 seconds? (quiet, warm, solemn, fairytale, bold…)
2. **Colors**: which exactly yes (a named shade or code: "dusty rose", "night gold", not just "blue"), and **which definitely not**.
3. What should be **alive** (gentle motion, light, parallax) and what should stay **still**?
4. Who is the site for, and what should the visitor do (book, write, buy)?
5. Languages: is Arabic or Hebrew (right-to-left) needed?
If they don't know, offer 2–3 options to pick from instead of an open question.

## Step 3. Three different directions, shown in the chat
- Make **3 truly different** directions, not 3 shades of one. For example: photographic, watercolor/artistic, graphic/high-contrast.
- Show **the image right in the chat** (a mockup screenshot), not a link to a design file they have to dig for.
- Under each: one line on "why this is you" and what will be alive.
- They pick one, and you develop only that one. Mixing is fine ("background from 2, fonts from 1").

## Step 4. How to build it so it is beautiful and works
**Artistic background, real text.**
- Generate the background or illustration with an image generator (Figma, Canva, Adobe, or any available one). Write a detailed prompt: style, light, palette in the person's words, composition with **empty space for text**, no lettering in the image.
- On top, use real HTML: headings, copy, buttons. Never bake text into the image (search engines, translation, accessibility, edits).
- Compress images (WebP/AVIF, responsive sizes), otherwise the beauty takes 10 seconds to load.

**Common mistakes. Don't make them:**
1. **The background ends in a flat color** while scrolling. Use one background scene for the whole site (a `position: fixed` layer with `inset: 0` and `object-fit: cover`, or `background-attachment: fixed` with an iOS fallback), and let the content scroll over it.
2. **Milky "glass" panels** behind text hide the picture and make everything dull. Keep blocks transparent; contrast comes from the text itself and **colored buttons**. If a panel is truly needed, use a soft local haze or shade behind one specific line only.
3. **Blurry glowing text** is unreadable. Keep text crisp: for example gold with a thin dark edge (a 1px dark `text-shadow`, no blur), or dark on light. Glow only as an accent on 1–2 words.
4. **Animating a flat cut-out object** (a bird, a butterfly, a silhouette from the image) looks like a smeared fly. A beautiful still silhouette is better. What can move: light, slow cloud drift, soft fade-in of blocks.
5. **A standard SaaS template**: a row of cards with icons, a purple-blue gradient, the same sans-serif everywhere. If you got that, redo it.
6. **Repeating the same tactic** when the person is unhappy. If they are frustrated, change the approach (another background style, another generator, another composition) instead of tweaking the same thing.

## Step 5. Check before showing
- **Readability**: text contrast at least 4.5:1 (check several spots of the background, especially light and busy ones), body text 16–18px or more.
- **Phone** (360–390px): background crops well, text doesn't cover the important part of the picture, buttons are large, no horizontal scroll. Show a mobile screenshot too.
- **Right-to-left** (Arabic, Hebrew): `dir="rtl"`, mirrored layout, a font with good Arabic glyphs, and check that the background composition doesn't fight text on the right.
- Speed: heavy images compressed, animations smooth.
- Take the screenshots yourself (browser or Playwright) and look at them before showing.

## Step 6. Only after "yes"
- Publishing, replacing the old version, any server change: **only after an explicit "yes" to a specific mockup**. Until then everything lives in the chat and a draft folder.
- Save the final decisions (palette with codes, fonts, background prompts, what is alive) in a file next to the project, so the next round doesn't start from zero.

## Connections and what to do without them
| Task | Best | If not connected |
|---|---|---|
| Background / illustration | Figma (image generation), Canva (image generation), Adobe | Give the person a ready prompt for any free image generator and ask them to send the result, or use their own photos |
| Mockup to show | HTML plus a browser screenshot right in the chat | A Figma frame, then a screenshot |
| References | The person sends them | Find examples with search and show 6–9 images for a quick "like / don't like" |
If a connection is missing, say in one line what it would give and suggest connecting it. Don't stop the work.

## How to talk to the person
- Short, warm, no jargon ("background panel", not "overlay with backdrop-filter").
- Show results as images, not descriptions.
- 15 minutes without a visible result: stop, say so honestly, and change the approach.
