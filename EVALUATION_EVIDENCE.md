# Bridge AI — Python evaluation evidence for CSC 425 Milestone 3

All metrics are computed in **`evaluation/evaluate.py` (Python)** from **the real AI algorithms in `engine.js`**. A tiny `bridge_adapter.js` runs the project's JavaScript functions and returns their predictions to Python. The app itself stays JavaScript because it runs in the browser; the evaluation is separate from the student-facing website.

## Reproduce

Install Python 3.9+ and Node.js 20+, then run from the project root:

```bash
npm run verify
# or: python evaluation/evaluate.py
```

The script loads 30 hand-labeled example descriptions, 26 questions (18 in scope, 8 out of scope), and 10 learning-roadmap scenarios from `fixtures.json`. All data are synthetic and created by the project team, not independently validated or gathered from real jobs.

## Results

- **Skill recognition:** exact-label baseline F1 72.9%; Bridge AI alias matcher F1 **93.5%** (65 TP, 7 FP, 2 FN).
- **Student questions:** baseline keyword overlap **25/26** overall (18/18 in-scope; 7/8 out-of-scope rejected). Bridge AI TF-IDF **25/26** overall (17/18 in-scope; 8/8 out-of-scope rejected).
- **Learning roadmap:** alphabetical baseline mean **50.6** assumed hours; A* mean **37.6** assumed hours across 10 examples (A* lower in 8, tied in 2).

The skill matcher can mistakenly extract optional or negated skills, and retrieval can miss short or differently worded questions. Assumed study hours are not time savings observed from students.

## Files

- `fixtures.json` — authored scenarios and expected answers
- `evaluate.py` — **Python calculations**, metrics, CSV and JSON writers
- `bridge_adapter.js` — calls actual `engine.js` functions so Python tests real website algorithms
- `results_summary.txt` — short results
- `results.json` — detailed predictions and metrics
- `case_results.csv` — per-description and per-question results
- `roadmap_results.csv` — A* versus alphabetical results for each scenario
- `roadmap_comparison.png` — optional chart for the Milestone 3 report

**There is intentionally NO AI Evaluation tab in the website.** The evaluation evidence belongs in this folder and the report.
