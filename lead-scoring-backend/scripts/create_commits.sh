#!/bin/bash
git init
git add .
git commit -m "chore: scaffold project structure"
git add app/models.py app/main.py
git commit -m "feat(api): add Offer model and /offer endpoint"
git add app/services/csv_handler.py
git commit -m "feat(upload): implement CSV upload and parsing"
git add app/services/rule_engine.py tests/test_rules.py
git commit -m "feat(rules): add deterministic rule engine and tests"
git add app/services/ai_engine.py
git commit -m "feat(ai): add Gemini integration template and AI scoring"
git add app/services/csv_handler.py app/main.py
git commit -m "feat(export): add results CSV export and docs"
git add Dockerfile vercel.json README.md
git commit -m "chore: Dockerfile and vercel config"
echo "Done. Inspect commits before pushing to remote."
