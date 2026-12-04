#!/bin/sh
set -e
git init
git add .
git commit -m "Comparator sensitivity in matched disproportionality analysis" -m "44 signals, 580 matched analyses on FAERS via openFDA. Includes the full API response cache for network-free reproduction."
git branch -M main
gh repo create comparator-sensitivity --public --source=. --remote=origin --push
