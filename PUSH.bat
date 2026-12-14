@echo off
REM The repository already exists on GitHub and your commit already exists
REM here. This only connects the two and uploads. No gh, no token typed in.
REM Windows will open a browser once to confirm it is you - approve it there.

cd /d "%~dp0"

git branch -M main
git remote remove origin 2>nul
git remote add origin https://github.com/royallight1999-jpg/comparator-sensitivity.git
git push -u origin main

echo.
echo ================================================================
echo  Done. Open: https://github.com/royallight1999-jpg/comparator-sensitivity
echo ================================================================
pause
