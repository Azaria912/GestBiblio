@echo off
setlocal
echo === 1. Tests ===
python -m unittest discover tests -v
if errorlevel 1 goto :erreur
echo.
echo === 2. Commits par membre ===
git shortlog -sn --all
echo.
echo === 3. Contributions par module ===
call :mod stockage.py Franck
call :mod livres.py Anicet
call :mod membres.py Armand
call :mod emprunts.py Carlos
call :mod stats.py Aimee
goto :pr
:mod
echo -- %~1 (responsable : %~2)
git log --format="%%an" -- "%~1"
exit /b 0
:pr
echo.
echo === 4. PR fusionnees ===
where gh >nul 2>nul
if errorlevel 1 (echo Installer gh puis : gh auth login) else (gh pr list --state merged --limit 200)
echo.
echo === 5. Revues ===
echo GitHub ^> Pull requests ^> Closed ^> filtre "Reviewed by"
exit /b 0
:erreur
echo ECHEC : corriger les tests.
exit /b 1