@echo off
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
 python -X utf8 labo.py --gpu
) else (
 py -3 -X utf8 labo.py --gpu
)
if errorlevel 1 echo Verification incomplete - voir les messages ci-dessus.
pause
