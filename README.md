# CCNA Cybersecurity (200-201) Study Series: Editable Sources

## Study app (`study-app/`)
The web app as published (dashboard, reader, quizzes, flashcards, CyberOps final review).
- `index.html`: the whole app (styles + script).
- `data.json`: textbook chapters, chapter quizzes, 160-question bank, flashcards, 30-day plan. Rebuild with `python3 tools/appdata.py` from the book folder.
- `cyberops.json`: CyberOps Associate 1.0 final-exam answer bank. Edit `data-src/cyberops_bank.py`, then run `python3 data-src/cyberops_bank.py`.
- `img/`, `files/`: diagrams and the downloadable PDFs.
- `.git/`: full change history (`git log` to view).
To run locally: `cd study-app && python3 -m http.server`, then open http://localhost:8000. Account sync and downloads only work inside Claude; locally, progress saves to the browser.

## Book PDFs
- `src/`: Markdown chapters and study plan. `90_exam.md`, `91_key.md`, `93_flashcards.md` are generated.
- `qbank/`: practice questions as Python data; `render.py` shuffles options deterministically.
- `tools/`: `build.py` (Markdown → PDF via pandoc + WeasyPrint), `style.css`, `diagrams.py`, `flashcards.py`, `appdata.py`.
- `html/`: built HTML of each book.

Rebuild (Python 3, pandoc, `pip install weasyprint beautifulsoup4`):

    python3 tools/diagrams.py
    (cd qbank && python3 render.py)
    python3 tools/flashcards.py
    for f in textbook exam key plan cards; do python3 tools/build.py build-configs/$f.json; done
