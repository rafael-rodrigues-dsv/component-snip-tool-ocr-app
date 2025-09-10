@echo off
echo OCR SCREEN CAPTURE APP v1.0.0 - TESSERACT OCR
echo =================================================

echo Verificando Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo Python nao encontrado! Instale Python 3.13.0+ primeiro.
    pause
    exit /b 1
)

echo Verificando versao do Python...
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
for /f "tokens=1,2 delims=." %%a in ("%PYTHON_VERSION%") do (
    if %%a LSS 3 (
        echo Python %%a.%%b detectado. Versao minima requerida: 3.13.0
        pause
        exit /b 1
    )
    if %%a EQU 3 if %%b LSS 13 (
        echo Python %%a.%%b detectado. Versao minima requerida: 3.13.0
        pause
        exit /b 1
    )
)

echo Python encontrado!

echo IMPORTANTE: Certifique-se que Tesseract esta instalado
echo Download: https://github.com/UB-Mannheim/tesseract/wiki
echo.

echo Iniciando aplicacao...
echo Aguarde... Win+Shift+S sera disparado automaticamente
echo Selecione a area da tela com o texto desejado
echo.

python main.py

if errorlevel 1 (
    echo.
    echo Erro na execucao!
    echo Verifique se Tesseract esta instalado corretamente
    pause
) else (
    echo.
    echo Execucao concluida!
)

pause