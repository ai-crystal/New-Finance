@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"

set "PYTHONUTF8=1"
set "PY=python"
where python >nul 2>nul
if errorlevel 1 (
    echo [ERROR] Python not found. Install Python 3.10+ and add it to PATH.
    pause
    exit /b 1
)

"%PY%" -c "import markdown, pygments, pymupdf, matplotlib" >nul 2>nul
if errorlevel 1 (
    echo [setup] Installing Python packages: markdown pygments pymupdf matplotlib ...
    "%PY%" -m pip install --quiet markdown pygments pymupdf matplotlib
)

if /i "%~1"=="figures" goto figures
if /i "%~1"=="check" goto check
if /i "%~1"=="site" goto site

set "BOOK=%~1"

echo [1/4] Site navigation ...
"%PY%" books\build\sitegen.py
if errorlevel 1 goto fail

echo [2/4] Manuscript check ...
if "%BOOK%"=="" (
    "%PY%" books\build\check_all.py
) else (
    "%PY%" books\build\check_all.py %BOOK%
)
if errorlevel 1 goto fail

echo [3/4] Building PDF ...
if "%BOOK%"=="" (
    "%PY%" books\build\build_pdf.py
) else (
    "%PY%" books\build\build_pdf.py %BOOK%
)
if errorlevel 1 goto fail

echo [4/4] Writing PDF metadata ...
"%PY%" books\build\stamp_meta.py
if errorlevel 1 goto fail
goto done

:figures
echo [figures] Redrawing figures ...
"%PY%" books\build\run_figures.py %2 %3
if errorlevel 1 goto fail
goto done

:check
echo [check] Manuscript check only ...
"%PY%" books\build\sitegen.py
"%PY%" books\build\check_all.py
goto done

:site
echo [site] Regenerating site navigation ...
"%PY%" books\build\sitegen.py
goto done

:fail
echo.
echo [ERROR] Build stopped. Fix the items above and run again.
pause
exit /b 1

:done
echo.
echo Done. PDFs are in output\, site entry is index.html.
pause
