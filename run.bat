@echo off
REM Script para executar o Kivy Login System no Windows
REM Uso: run.bat [opção]

setlocal EnableDelayedExpansion

echo ╔══════════════════════════════════════╗
echo ║   Kivy Login System - Launcher      ║
echo ╚══════════════════════════════════════╝
echo.

REM Verifica se Python está instalado
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo ❌ Python não encontrado!
    echo Por favor, instale Python 3.8 ou superior.
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo ✓ Python encontrado: %PYTHON_VERSION%

REM Função principal
if "%1"=="install" goto install
if "%1"=="start" goto start
if "%1"=="test" goto test
if "%1"=="clean" goto clean
goto usage

:install
echo.
echo 📦 Instalando dependências...
if not exist "venv" (
    echo Criando ambiente virtual...
    python -m venv venv
    echo ✓ Ambiente virtual criado
) else (
    echo ✓ Ambiente virtual encontrado
)
call venv\Scripts\activate.bat
python -m pip install --upgrade pip >nul 2>&1
pip install -r requirements.txt >nul 2>&1
echo ✓ Dependências instaladas
echo.
echo ✓ Instalação concluída!
echo Execute 'run.bat start' para iniciar a aplicação
goto end

:test
echo.
echo 🧪 Executando testes...
if not exist "venv" (
    echo ❌ Ambiente virtual não encontrado!
    echo Execute 'run.bat install' primeiro
    goto end
)
call venv\Scripts\activate.bat
python test_database.py
goto end

:start
echo.
echo 🚀 Iniciando aplicação...
if not exist "venv" (
    echo ❌ Ambiente virtual não encontrado!
    echo Execute 'run.bat install' primeiro
    goto end
)
call venv\Scripts\activate.bat
python main.py
goto end

:clean
echo.
echo 🧹 Limpando arquivos temporários...
if exist "__pycache__" rmdir /s /q __pycache__
if exist "test_users.txt" del test_users.txt
if exist "*.pyc" del *.pyc
echo ✓ Limpeza concluída
goto end

:usage
echo Uso: run.bat [opção]
echo.
echo Opções:
echo   install  - Instala dependências
echo   start    - Inicia a aplicação
echo   test     - Executa testes
echo   clean    - Limpa arquivos temporários
echo.
echo Exemplo: run.bat install
goto end

:end
echo.
pause
