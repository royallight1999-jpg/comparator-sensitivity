@echo off
REM Pushes the journal submission package and the Zenodo metadata to GitHub,
REM then tags a release so Zenodo can mint a DOI.
cd /d "%~dp0"

git add -A
git commit -m "Journal submission package and Zenodo metadata" -m "Drug Safety manuscript, cover letter and READUS-PV checklist. Title extended to name the database per READUS-PV item 1a. Adds .zenodo.json and CITATION.cff for the Zenodo deposit."
git push

echo.
echo ================================================================
echo  Pushed. Now create the release that mints the DOI:
echo.
echo    git tag -a v1.0.0 -m "First archived release"
echo    git push origin v1.0.0
echo.
echo  Then on GitHub: Releases - Draft a new release - choose v1.0.0
echo  - Publish release. Zenodo picks it up automatically.
echo ================================================================
pause
