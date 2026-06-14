@echo off
setlocal

echo ========================================================
echo       UNITY TRANSLATION TOOLKIT - EXTRAER TODO
echo ========================================================
echo.
echo Asegurate de haber copiado los archivos del juego (carpeta _Data, o archivos .assets, .level, .dll) 
echo dentro de la carpeta "Input" antes de continuar.
echo.
pause

set INPUT_DIR=%~dp0Input
set OUTPUT_DIR=%~dp0Output

if not exist "%INPUT_DIR%" mkdir "%INPUT_DIR%"
if not exist "%OUTPUT_DIR%" mkdir "%OUTPUT_DIR%"

echo.
echo [1/2] Extrayendo Assets e Interfaz...
python "%~dp0Extraer_Assets.py" "%INPUT_DIR%" "%OUTPUT_DIR%\Assets_Traduccion.json"

echo.
echo [2/2] Extrayendo Dialogos del Codigo (DLL)...
"%~dp0Extraer_DLL.exe" "%INPUT_DIR%" "%OUTPUT_DIR%\DLL_Traduccion.tsv"
python "%~dp0tsv_to_json.py" "%OUTPUT_DIR%\DLL_Traduccion.tsv" "%OUTPUT_DIR%\DLL_Traduccion.json"
del "%OUTPUT_DIR%\DLL_Traduccion.tsv"

echo.
echo ========================================================
echo Extraccion completada.
echo Por favor revisa la carpeta "Output" para encontrar tus archivos .json.
echo ========================================================
pause
