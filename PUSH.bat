@echo off
REM One-step publish. Run this from a terminal where your GitHub account is
REM already signed in (GitHub CLI, or git with your credential manager).
REM It creates the repository and pushes. Nothing here touches your password.

git init
git add .
git commit -m "Comparator sensitivity in matched disproportionality analysis" -m "44 signals, 580 matched analyses on FAERS via openFDA. Includes the full API response cache for network-free reproduction."
git branch -M main

REM If you have the GitHub CLI (gh), this creates the repo and pushes in one go:
gh repo create comparator-sensitivity --public --source=. --remote=origin --push

REM If you do NOT have gh: create an empty repo named exactly
REM   comparator-sensitivity
REM on github.com first, then run these two lines instead:
REM   git remote add origin https://github.com/royallight1999-jpg/comparator-sensitivity.git
REM   git push -u origin main

pause
