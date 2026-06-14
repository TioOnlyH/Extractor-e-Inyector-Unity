@echo off
setlocal

echo ========================================================
echo       UNITY TRANSLATION TOOLKIT - INYECTAR TODO
echo ========================================================
echo.
echo Este proceso leera los archivos traducidos en la carpeta "Output"
echo e inyectara las traducciones en los archivos originales dentro de la carpeta "Input".
echo.
pause

set INPUT_DIR=%~dp0Input
set OUTPUT_DIR=%~dp0Output

if not exist "%INPUT_DIR%" mkdir "%INPUT_DIR%"
if not exist "%OUTPUT_DIR%" mkdir "%OUTPUT_DIR%"

echo.
echo [1/2] Inyectando Assets e Interfaz...
python "%~dp0Inyectar_Assets.py" "%INPUT_DIR%" "%OUTPUT_DIR%\Assets_Traduccion.json"

echo.
echo [2/2] Inyectando Dialogos en el Codigo (DLL)...
python "%~dp0json_to_tsv.py" "%OUTPUT_DIR%\DLL_Traduccion.json" "%OUTPUT_DIR%\DLL_Traduccion.tsv"
"%~dp0Inyectar_DLL.exe" "%INPUT_DIR%" "%OUTPUT_DIR%\DLL_Traduccion.tsv"
del "%OUTPUT_DIR%\DLL_Traduccion.tsv"

echo.
echo ========================================================
echo Inyeccion completada con exito.
echo Los archivos de la carpeta "Input" ahora estan parcheados.
echo Puedes moverlos de vuelta a la carpeta original del juego.
echo ========================================================
pause
