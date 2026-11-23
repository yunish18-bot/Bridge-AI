# Bridge AI — student-facing website

**This is the website only. There is NO AI Evaluation page or AI Evaluation tab, and NO comparison dashboard in the website.**

## Launch
- Double-click `OPEN_BRIDGE_AI.html` (all code embedded), or open `index.html` from this folder (requires the adjacent CSS and JS files).
- The website uses the cream background, forest-green buttons and gold accents from the supplied reference screenshot.

## Student-facing sections
Overview, Career Match, Applications, Deadlines, Budget Planner, Student Assistant and Resources. The AI skill matcher and A* learning roadmap run in the browser.

## GitHub
Copy the CONTENTS of this folder into the cloned `Bridge-AI` repository root, overwriting older `index.html`, `style.css`, `app.js`, `data.js` and `engine.js`. Do not copy the containing `BRIDGE_AI_FINAL_NO_EVALUATION_PAGE` folder into the repo. Open the `index.html` from the repository root and verify colors before committing.

```bash
node tests/test-engine.js
git status
git add index.html style.css app.js data.js engine.js README.md package.json .gitignore tests .github OPEN_BRIDGE_AI.html
git diff --cached --name-only
git commit -m "Milestone 3: working Bridge AI site, no evaluation page"
git push origin HEAD
```

Do not commit `api.env`, `.env`, or any API keys. The Python evaluations are separate in `Milestone3-Python-Evidence` and are NOT part of this website folder.
