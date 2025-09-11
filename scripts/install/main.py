#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path

def check_tesseract_installed():
    """Verifica se Tesseract já está instalado no sistema"""
    import sys
    from pathlib import Path
    
    # Adicionar src ao path para importar o checker
    src_path = Path(__file__).parent.parent.parent / "src"
    sys.path.insert(0, str(src_path))
    
    from infrastructure.system.tesseract_checker import TesseractChecker
    
    found, path, version = TesseractChecker.find_tesseract()
    
    if found:
        if path == "tesseract":
            print(f"✅ Tesseract encontrado: {version}")
        else:
            print(f"✅ {version} (encontrado em {path})")
        return True
    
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
        print("🔄 Atualizando pip...")
        result = subprocess.run([python_exe, "-m", "pip", "install", "--upgrade", "pip"], 
                              capture_output=True, text=True)
        if result.returncode != 0:
            print(f"⚠️ Aviso pip: {result.stderr}")
        
        print("📦 Instalando dependências...")
        result = subprocess.run([python_exe, "-m", "pip", "install", "-r", str(requirements_path)], 
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Dependências Python instaladas!")
            return True
        else:
            print(f"❌ Erro na instalação:")
            print(result.stderr)
            return False
        
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        return False

if __name__ == "__main__":
    success = install_dependencies()
    sys.exit(0 if success else 1)