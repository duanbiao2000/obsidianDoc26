@echo off
setlocal EnableExtensions

echo ============================================================
echo  Vault structure report generator
echo  Overview: L4 + full depth + .trash appendix
echo ============================================================
echo.

where py >nul 2>nul
if not errorlevel 1 goto with_py
python "%~dp0gen_vault_tree.py" --levels 4
goto finish

:with_py
py -3 "%~dp0gen_vault_tree.py" --levels 4

:finish
echo.
if errorlevel 1 (
    echo [FAILED] Generation exited with an error. See the message above.
) else (
    echo [DONE] Reports written to:
    echo   "%~dp0..\..\reports"
    echo See the full paths printed above.
)
echo.
pause
endlocal