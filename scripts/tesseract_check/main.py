#!/usr/bin/env python3
import subprocess
import sys

def find_tesseract_path():
    """Tenta encontrar Tesseract em locais comuns"""
    import os
    from pathlib import Path
    
    common_paths = [
        r"C:\Program Files\Tesseract-OCR\tesseract.exe",
        r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
        r"C:\Tesseract-OCR\tesseract.exe"
    ]
    
    for path in common_paths:
        if Path(path).exists():
            return path
    return None

def check_tesseract():
    """Verifica se Tesseract está instalado e acessível"""
    
    print("🔍 Verificando Tesseract OCR...")
    
    # Tentar comando direto primeiro
    try:
        result = subprocess.run(["tesseract", "--version"], 
                              capture_output=True, text=True, check=True)
        version = result.stdout.split('\n')[0]
        print(f"✅ {version}")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        pass
    
    # Tentar encontrar em locais comuns
    tesseract_path = find_tesseract_path()
    if tesseract_path:
        try:
            result = subprocess.run([tesseract_path, "--version"], 
                                  capture_output=True, text=True, check=True)
            version = result.stdout.split('\n')[0]
            print(f"✅ {version} (encontrado em {tesseract_path})")
            
            # Configurar pytesseract para usar este caminho
            import pytesseract
            pytesseract.pytesseract.tesseract_cmd = tesseract_path
            print("✅ Caminho configurado automaticamente!")
            return True
        except Exception:
            pass
    
    print("❌ Tesseract não encontrado!")
    print()
    print("📥 SOLUÇÕES:")
    print("1. Reinicie o terminal/aplicação")
    print("2. Adicione ao PATH: C:\\Program Files\\Tesseract-OCR")
    print("3. Consulte: docs/INSTALAR_TESSERACT.md")
    print()
    return False

if __name__ == "__main__":
    success = check_tesseract()
    if not success:
        input("Pressione Enter após instalar o Tesseract...")
    sys.exit(0 if success else 1)