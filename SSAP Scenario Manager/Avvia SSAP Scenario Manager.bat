@echo off
rem Avvia SSAP Scenario Manager. Si puo' trascinare una cartella madre sopra questo file.
cd /d "%~dp0"
python -c "import PySide6, docx, matplotlib, fitz, pandas, PIL" 1>nul 2>nul
if errorlevel 1 (
    echo Installazione delle librerie necessarie...
    python -m pip install -r requirements.txt
)
where pythonw >nul 2>nul
if %errorlevel%==0 (
    start "" pythonw "%~dp0app.py" %*
) else (
    start "" python "%~dp0app.py" %*
)
