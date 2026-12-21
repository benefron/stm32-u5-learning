# Learning guide

Source of the lesson guide page (built in task G2, `plan/PLAN.md`).

| File | What it holds |
|---|---|
| `index.html` | The page: styles and the empty frame |
| `app.js` | Reads `modules/index.json` and one module file, and draws the lesson |
| `progress.js` | The tick, comment and answer controls under each step, and saving them |
| `modules/index.json` | The lessons, in order |
| `modules/L00.json` ... | One lesson each: goal, done-when, videos (with chapters), reading, concepts, steps, files to fill in, notebook questions |

`python3 tools/check_guide.py` checks every field. The module text is plain: a term is explained where it first appears.
Video lengths, dates and chapters are read from the YouTube page, not guessed; a video with no chapters says so.

**What the page saves.** Each step has a "done" tick and a comment, and a step with an `answer`
field (`label`, `kind` = `text` or `number`, optional `unit`) has an input too. They are saved in the
artifact's own database (the `db` capability, owner-only writing), collection `progress`, one record
per step with id `<lesson>.s<step number>` and data `{done, comment, answer, updated_at}`. Claude reads
them with `db_list` and writes each lesson README from them. A record follows the step's **number**, so
inserting or removing a step in a lesson that has saved answers moves them to another step.
