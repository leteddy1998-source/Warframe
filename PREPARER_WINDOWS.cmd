@echo off
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
 python assembler.py
) else (
 py -3 assembler.py
)
if errorlevel 1 (
 echo Echec de la preparation.
) else (
 echo Pret. Ouvrir Warframe_Market_Assistant_v15_1.pyw
)
pause
