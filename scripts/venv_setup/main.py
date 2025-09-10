#!/usr/bin/env python3
import subprocess
import sys
import os
from pathlib import Path

def setup_venv():
    """Cria e configura ambiente virtual"""
    
    project_root = Path(__file__).parent.parent.parent
    venv_path = project_root / ".venv"
    
    print("🔧 Configurando ambiente virtual...")
    
    # Verificar se já existe
    if venv_path.exists():
        python_exe = venv_path / "Scripts" / "python.exe" if os.name == 'nt' else venv_path / "bin" / "python"
        if python_exe.exists():
            return str(python_exe)
    
    # Criar venv apenas se não existir
    print("📦 Criando ambiente virtual...")
    try:
        subprocess.run([sys.executable, "-m", "venv", str(venv_path)], 
                      check=True, capture_output=True)
        print("✅ Ambiente virtual criado!")
    except subprocess.CalledProcessError as e:
        print(f"❌ Erro ao criar venv: {e}")
        return False
    
    # Definir executável Python do venv
    python_exe = venv_path / "Scripts" / "python.exe" if os.name == 'nt' else venv_path / "bin" / "python"
    
    print(f"🐍 Configurando Python: {python_exe}")
    
    # Atualizar pip apenas na criação
    try:
        subprocess.run([str(python_exe), "-m", "pip", "install", "--upgrade", "pip"], 
                      check=True, capture_output=True)
        print("✅ Pip configurado!")
    except subprocess.CalledProcessError:
        print("⚠️ Aviso: Não foi possível atualizar pip")
    
    return str(python_exe)

if __name__ == "__main__":
    python_path = setup_venv()
    if python_path:
        print(f"✅ Ambiente virtual pronto: {python_path}")
        sys.exit(0)
    else:
        sys.exit(1)