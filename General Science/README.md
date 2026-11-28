# BCS General Science & Technology — Bengali Study Book

This folder contains the chapter-wise Bengali study book for the BCS written examination.

## Files

- \`source.html\` — retained source version of the 251 questions and their original order.
- \`book.html\` — edited, chapter-wise book with varied answer layouts, embedded photo references, figures, clickable contents and PDF bookmarks.
- \`main.pdf\` — final dark-theme A4 PDF. Photographs and diagrams are embedded as actual image data, not external links.
- \`main.tex\` — editable LaTeX text-source export.
- \`image_sources.json\` — photo metadata, creator, license, source page and download URL.
- \`assets/diagrams/\` — sixteen editable SVG diagrams and high-resolution PNG renders.
- \`assets/images/\` — twelve resized, licensed photographs used in the book.
- \`QA_AUDIT.md\` — question-count, editorial and science-correction audit.
- \`tools/create_diagrams.py\` — creates the ten vector diagrams and PNG renders.
- \`tools/download_assets.py\` — downloads and optimizes the licensed photo files.
- \`tools/build_book.py\` — validates all questions and images, syncs credits, builds PDF and exports LaTeX.

## Build locally

Install Python 3.11+, Noto Bengali fonts, Pandoc, and the Python packages below:

\`\`\`bash
pip install beautifulsoup4 pillow weasyprint cairosvg
python tools/create_diagrams.py
python tools/download_assets.py
python tools/build_book.py
\`\`\`

The PDF is rendered with WeasyPrint and Noto Sans Bengali so Bengali punctuation and conjunct letters remain readable. The LaTeX export is produced by Pandoc for further editing.

## Image and diagram policy

The book uses 12 photographs from CDC/NIOSH, NASA/SPDF, USGS, Pexels and Unsplash. The source, creator and license are recorded in \`image_sources.json\` and printed in the image-credit section. Photographs are resized and compressed for the PDF; the original image pages remain linked. Eleven simplified teaching diagrams are included near the questions they explain; their editable SVG originals are kept beside the PNG renders. They are labelled as teaching diagrams, not photographs or experimental results.

## Question coverage

All 251 source questions are retained, arranged into five subject chapters. Repeated questions are kept because they appeared separately in the source material; their answers point back to the earlier explanation where appropriate. The one question whose wording is unclear in the supplied source is explicitly marked for confirmation rather than guessed.


## Editorial revision (November 2026)

Question-specific answer layouts replace the earlier repeated answer-card pattern. Five new original diagrams cover the photoelectric effect, myopia correction, Doppler shift, eutrophication and acid rain. The book contains 12 credited photographs and 16 original teaching diagrams.
