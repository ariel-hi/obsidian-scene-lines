-- Sprig Scenes · CopySprig · SPDX-License-Identifier: 0BSD
-- For manuscripts where every top-level horizontal rule marks a scene.
-- Pandoc has already merged ***, * * *, --- and ___ into HorizontalRule.
local marker = [[<w:p><w:pPr><w:keepNext/><w:ind w:left="0" w:right="0" w:firstLine="0"/><w:jc w:val="center"/></w:pPr><w:r><w:t>***</w:t></w:r></w:p>]]

function Pandoc(doc)
  if FORMAT ~= "docx" then return end
  -- Walk only the document body. Preserve rules nested in quotes, lists,
  -- tables, notes and fenced divs. Keep metadata and inline text intact.
  for i, block in ipairs(doc.blocks) do
    if block.t == "HorizontalRule" then
      doc.blocks[i] = pandoc.RawBlock("openxml", marker)
    end
  end
  return doc
end
