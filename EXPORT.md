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

## Check before importing a full book

[Vellum’s Word preparation guide](https://help.vellum.pub/importing/preparing/) describes the centered three-star marker for an ornamental break. Try one chapter and check each scene boundary before importing the rest. The Word file carries the marker. Choose the ornament in your book design software.

I verified the exported Word structure with Pandoc 3.9 and checked the rendered sample. I haven’t tested the final import in Vellum. To repeat the conversion checks, run `python test-scenes.py` with Pandoc on your path. The filter and sample use the included 0BSD license.
