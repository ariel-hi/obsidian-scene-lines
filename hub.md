---
schema: 1
type: snippet
name: "Sprig Scenes"
tagline: "Six scene breaks for fiction and journals. Choose one per note and keep the Markdown portable."
author: ariel-hi
categories: [writer, typography]
tags: [scene-breaks, markdown, horizontal-rule]
screenshots:
  - https://raw.githubusercontent.com/ariel-hi/obsidian-scene-lines/main/preview.jpg
files:
  - path: sprig-scenes.css
    type: css
---

# Sprig Scenes

Use a wave for a sea story and three diamonds for a journal. Put `***` between two paragraphs. A single property controls all the scene breaks in that note. If you move the file to a plain Markdown reader, the breaks are still horizontal rules.

[Preview a scene and copy a sample note on CopySprig](https://copysprig.com/css-dividers/#obsidian) · [Download the CSS](https://copysprig.com/downloads/sprig-scenes.css)

![Six horizontal rules on light and dark paper. Spark has three stars, Orbit a ring, Deco three diamonds, Bloom a flower, Pulse a heartbeat and Tide a wave.](https://raw.githubusercontent.com/ariel-hi/obsidian-scene-lines/main/preview.jpg)

## Try it in one note

1. Download [sprig-scenes.css](https://github.com/ariel-hi/obsidian-scene-lines/blob/main/sprig-scenes.css). In Obsidian on desktop, open **Settings → Appearance → CSS snippets**. Open the snippets folder, put the file there, reload snippets and turn on **sprig-scenes**.
2. Open [Last ferry](https://github.com/ariel-hi/obsidian-scene-lines/blob/main/last-ferry.md) in your vault, or paste the following into a new empty note in Source mode.
3. Switch to Reading view. Change `sprig-tide` to `sprig-orbit` in the note’s `cssclasses` list to swap the waves for a ring.

```markdown
---
cssclasses:
  - sprig-tide
---

# Last ferry

Mara fed her last coin to the ticket machine. It printed a date fifty years from now.

***

At the far pier, an old woman waved. She was wearing Mara’s coat.
```

If the note already has properties, add just one of the names below to the existing `cssclasses` list. Keep blank lines above and below each break.

| Class | Motif |
| --- | --- |
| `sprig-spark` | Three four-pointed stars |
| `sprig-orbit` | A ring and two satellites |
| `sprig-deco` | Three diamonds |
| `sprig-bloom` | A small flower |
| `sprig-pulse` | A single heartbeat |
| `sprig-tide` | Two waves |

## Take your chapter to Word

A wave in Obsidian can become a line drawing in Word. I’m Ariel from CopySprig. I added an optional [Pandoc filter](https://github.com/ariel-hi/obsidian-scene-lines/blob/main/EXPORT.md) that exports a centered line of three asterisks instead. Use it only when every top-level rule is a scene break.

[Download the example chapter and filter](https://github.com/ariel-hi/obsidian-scene-lines/releases/download/v1.1.0/sprig-scenes-1.1.0.zip) · [View the filter](https://github.com/ariel-hi/obsidian-scene-lines/blob/main/sprig-scenes.lua)

## What changes

- The snippet targets rendered horizontal rules in notes with a listed class. It leaves the Markdown unchanged. Notes without the class keep their usual rules.
- A rule inherits its text color. Print and forced colors use a plain border. The ornament has no text, animation, external fonts, scripts or network requests.
- To undo the effect, remove the class from one note or turn off the snippet for the vault.
- Want a finer line? Add the following to a separate CSS snippet for the Tide design.

```css
.sprig-tide {
  --sprig-weight: 1px;
}
```

## Compatibility

Reading view is the primary target. Live Preview can show the ornament where the editor renders a horizontal rule away from the cursor. Source mode shows Markdown. The preview above was rendered from the CSS in a browser. We checked light and dark examples and representative note markup in Chrome. Native Obsidian and individual themes have not been tested. If you see a second ornament, try disabling other horizontal rule snippets first.

[Obsidian setup instructions](https://obsidian.md/help/snippets) · [Note properties](https://obsidian.md/help/properties)

Made for CopySprig by Edamame Makers with Codex, an AI assistant. Independent community resource. Released under [0BSD](https://github.com/ariel-hi/obsidian-scene-lines/blob/main/LICENSE).
