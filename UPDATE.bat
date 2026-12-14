@echo off
REM Pushes the finished paper (email and date filled in) to GitHub.
cd /d "%~dp0"
git add preprint.md preprint.pdf MANUSCRIPT.md
git commit -m "Add corresponding author email, update manuscript date"
git push
echo.
echo ================================================================
echo  Done. https://github.com/royallight1999-jpg/comparator-sensitivity
echo ================================================================
pause
