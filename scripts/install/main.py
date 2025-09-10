#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path

def check_tesseract_installed():
    """Verifica se Tesseract já está instalado no sistema"""
    try:
        result = subprocess.run(["tesseract", "--version"], 
                              capture_output=True, text=True, check=True)
        version = result.stdout.split('\n')[0]
        print(f"✅ Tesseract encontrado: {version}")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def get_venv_python():
    """Retorna caminho do Python do venv se existir"""
    venv_path = Path(__file__).parent.parent.parent / ".venv"
    if venv_path.exists():
        python_exe = venv_path / "Scripts" / "python.exe"
        if python_exe.exists():
            return str(python_exe)
    return sys.executable

def install_dependencies():
    """Instala dependências do Tesseract OCR"""
    
    print("📦 Verificando dependências...")
    
    # Verificar se Tesseract já está instalado
    if check_tesseract_installed():
        print("✅ Tesseract já disponível no sistema!")
    else:
        print("⚠️ Tesseract não encontrado no sistema")
        print("💡 Instale Tesseract: https://github.com/UB-Mannheim/tesseract/wiki")
    
    # Usar Python do venv se disponível
    python_exe = get_venv_python()
    requirements_path = Path(__file__).parent.parent.parent / "requirements.txt"
    
    try:
        subprocess.run([python_exe, "-m", "pip", "install", "--upgrade", "pip"], 
                      check=True, capture_output=True)
        
        subprocess.run([python_exe, "-m", "pip", "install", "-r", str(requirements_path)], 
                      check=True, capture_output=True)
        
        print("✅ Dependências Python instaladas!")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro na instalação: {e}")
        return False

if __name__ == "__main__":
    success = install_dependencies()
    sys.exit(0 if success else 1)