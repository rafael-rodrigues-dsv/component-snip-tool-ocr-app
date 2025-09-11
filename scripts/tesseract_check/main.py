#!/usr/bin/env python3
import subprocess
import sys

def check_tesseract():
    """Verifica se Tesseract está instalado e acessível"""
    import sys
    from pathlib import Path
    
    print("🔍 Verificando Tesseract OCR...")
    
    # Adicionar src ao path para importar o checker
    src_path = Path(__file__).parent.parent.parent / "src"
    sys.path.insert(0, str(src_path))
    
    from infrastructure.system.tesseract_checker import TesseractChecker
    
    found, path, version = TesseractChecker.find_tesseract()
    
    if found:
        if path == "tesseract":
            print(f"✅ {version}")
        else:
            print(f"✅ {version} (encontrado em {path})")
            TesseractChecker.configure_pytesseract(path)
            print("✅ Caminho configurado automaticamente!")
        return True
    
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