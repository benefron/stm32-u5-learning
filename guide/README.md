# Learning guide

Source of the lesson guide page (built in task G2, `plan/PLAN.md`).

| File | What it holds |
|---|---|
| `index.html` | The page: styles and the empty frame |
| `app.js` | Reads `modules/index.json` and one module file, and draws the lesson |
| `modules/index.json` | The lessons, in order |
| `modules/L00.json` ... | One lesson each: goal, done-when, videos (with chapters), reading, concepts, steps, files to fill in, notebook questions |

`python3 tools/check_guide.py` checks every field. The module text is plain: a term is explained where it first appears.
Video lengths, dates and chapters are read from the YouTube page, not guessed; a video with no chapters says so.
