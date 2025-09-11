#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🤖 OCR SCREEN CAPTURE APP v1.0.0
Aplicação para captura de tela com Win+Shift+S e extração de texto via EasyOCR

Ponto de entrada principal da aplicação
"""

import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Verifica se Python é versão 3.13.0+"""
    import sys
    if sys.version_info < (3, 13):
        print(f"❌ Python {sys.version_info.major}.{sys.version_info.minor} detectado")
        print("⚠️ Versão mínima requerida: Python 3.13.0")
        return False
    return True

def check_dependencies():
    """Verifica se dependências estão instaladas"""
    python_exe = get_python_executable()
    try:
        result = subprocess.run([python_exe, "-c", 
                               "import PIL, pyautogui, numpy, pytesseract, keyboard"], 
                              capture_output=True, check=True)
        return True
    except subprocess.CalledProcessError:
        return False

def get_python_executable():
    """Retorna o executável Python correto (venv se disponível)"""
    venv_path = Path(__file__).parent / ".venv"
    if venv_path.exists():
        python_exe = venv_path / "Scripts" / "python.exe"
        if python_exe.exists():
            return str(python_exe)
    return sys.executable

def run_script(script_path):
    """Executa um script Python"""
    try:
        python_exe = get_python_executable()
        result = subprocess.run([python_exe, str(script_path)], check=True)
        return True
    except subprocess.CalledProcessError:
        return False

def main():
    """Ponto de entrada principal da aplicação"""
    
    print("🤖 OCR SCREEN CAPTURE APP v1.0.0")
    print("=" * 40)
    
    # Verificar versão do Python
    if not check_python_version():
        return 1
    
    scripts_dir = Path(__file__).parent / "scripts"
    
    # 0. Configurar ambiente virtual (silencioso se já existe)
    venv_path = Path(__file__).parent / ".venv"
    if not venv_path.exists():
        print("🔧 Configurando ambiente virtual...")
        if not run_script(scripts_dir / "venv_setup" / "main.py"):
            print("⚠️ Continuando sem ambiente virtual...")
    else:
        run_script(scripts_dir / "venv_setup" / "main.py")  # Executa silenciosamente
    
    # 1. Limpeza de arquivos temporários
    print("🧹 Executando limpeza...")
    run_script(scripts_dir / "cleanup" / "main.py")
    
    # 2. Verificar e instalar dependências
    if not check_dependencies():
        print("📦 Instalando dependências...")
        if not run_script(scripts_dir / "install" / "main.py"):
            print("❌ Falha na instalação de dependências!")
            return 1
        
        # Verificar novamente após instalação
        if not check_dependencies():
            print("❌ Dependências ainda não disponíveis após instalação!")
            return 1
    
    # 3. Verificar Tesseract OCR
    print("🔍 Verificando Tesseract...")
    if not run_script(scripts_dir / "tesseract_check" / "main.py"):
        print("❌ Tesseract não instalado! Instale antes de continuar.")
        return 1
    
    # 4. Executar aplicação principal
    print("🚀 Iniciando aplicação OCR...")
    return 0 if run_script(scripts_dir / "execute" / "main.py") else 1

if __name__ == "__main__":
    exit(main())