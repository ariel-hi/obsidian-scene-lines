# Keep scene breaks when you export Markdown to Word

A line of three asterisks in Markdown can turn into a drawn rule in Word. I’m Ariel from CopySprig. I made this small [Pandoc](https://pandoc.org/installing.html) filter to put three literal asterisks in a centered paragraph between scenes. The source file stays unchanged.

## Try the sample first

1. Unzip the [export kit](https://github.com/ariel-hi/obsidian-scene-lines/releases/download/v1.1.0/sprig-scenes-1.1.0.zip). Open `last-ferry.docx` to see the expected result.
2. If you have Pandoc installed, open a terminal in the unzipped folder and run this command.

```sh
pandoc last-ferry.md --lua-filter=sprig-scenes.lua -o my-test.docx
```

3. Open `my-test.docx`. Between the ticket machine and the woman on the pier, select the three stars as text. They should sit in the middle of their own line.

## Use a chapter

Use this only when **every top-level horizontal rule separates scenes**. Pandoc treats `***`, `* * *`, `---` and `___` as the same kind of rule when surrounded by blank lines. Check for other uses before exporting. A row of dashes directly under text can instead mark a heading.

Put a copy of your chapter next to `sprig-scenes.lua`. Substitute your filename and choose a fresh output name.

```sh
pandoc "My chapter.md" --lua-filter=sprig-scenes.lua -o "Chapter for import.docx"
```

The filter changes only top-level rules in DOCX output. It skips rules inside quotes, lists, tables, notes and fenced divs. It leaves code blocks alone. You can use it without Obsidian or CSS. The separate [Sprig Scenes stylesheet and preview](https://copysprig.com/css-dividers/#obsidian) decorate the same breaks while you write in Obsidian.

## A scene heading after a break

In [Last ferry](reading-room/01-tide.md), Mara buys a ticket dated fifty years in the future. Suppose you want to name that jump in time. Put a heading after the break, with a blank line between them.

```markdown
Mara fed her last coin to the ticket machine. It printed a date fifty years from now.

***

## Fifty years later

At the far pier, an old woman waved. She was wearing Mara’s coat.
```

I tried three versions of that transition in each of the [six CopySprig sample notes](https://copysprig.com/downloads/sprig-scenes-reading-room.zip). Here’s what appeared between the paragraphs.

| Markdown between paragraphs | Word via Pandoc 3.9 and Sprig Scenes | RTF via Standard Manuscript Format Export 1.2.0 |
| --- | --- | --- |
| `***` alone | Centered `***` | Centered `#` |
| `***` followed by the heading above | Centered `***`, then the heading | Centered “Fifty years later” |
| Heading alone | Heading | Centered “Fifty years later” |

**If the heading is enough, leave out the stars.** That gives you one cue in either export. If you want a symbol alone, keep the stars and remove the heading. Check the recipient’s formatting instructions before choosing a file type.

I checked the Word document XML and the RTF text from [Beth Dean’s parser and RTF exporter](https://github.com/hexennacht666/obsidian-standard-manuscript-format/tree/a30f9e66bdc09b6fa23ae40da14869caacfcf631). Neither put the note’s `cssclasses` property into the story. I ran the exporter outside Obsidian with its default settings. I haven’t checked the native app or desktop Word. The RTF column applies only to that exporter, which runs independently of the Pandoc filter.

## When only some rules mark scenes

A line before an author’s note can stay a line. I tested this example in Pandoc 3.9 and 3.10 with the [selective filter from CopySprig’s Quarto extension](https://github.com/ariel-hi/quarto-scene-break/tree/v1.0.0). You can use it directly in Pandoc.

Save [scene-break.lua](https://raw.githubusercontent.com/ariel-hi/quarto-scene-break/v1.0.0/_extensions/scene-break/scene-break.lua) beside a new file named `chapter.md`. Use this filter on its own. Keep the blank lines in the sample.

```markdown
The key turned once.

::: {.scene-break}

***

:::

Somebody on the other side turned it back.

***

Author’s note
```

```sh
pandoc chapter.md --lua-filter=scene-break.lua -o selected-scenes.docx
```

In `selected-scenes.docx`, the first break is selectable text. The second stays an ordinary Word rule. Some previews hide that line. Only wrap the rules you want to change, and keep a copy of your original draft.

## Check before importing a full book

[Vellum’s Word preparation guide](https://help.vellum.pub/importing/preparing/) describes the centered three-star marker for an ornamental break. Try one chapter and check each scene boundary before importing the rest. The Word file carries the marker. Choose the ornament in your book design software.

I verified the exported Word structure with Pandoc 3.9 and checked the rendered sample. I haven’t tested the final import in Vellum. To repeat the conversion checks, run `python test-scenes.py` with Pandoc on your path. The filter and sample use the included 0BSD license.
