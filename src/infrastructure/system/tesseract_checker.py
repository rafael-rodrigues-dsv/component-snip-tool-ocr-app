"""
Utilitário centralizado para verificação do Tesseract OCR
"""

import subprocess
from pathlib import Path
from typing import Optional, Tuple

class TesseractChecker:
    """Verificador centralizado do Tesseract OCR"""
    
    @staticmethod
    def find_tesseract() -> Tuple[bool, Optional[str], Optional[str]]:
        """
        Encontra e verifica Tesseract OCR
        
        Returns:
            Tuple[bool, Optional[str], Optional[str]]: (encontrado, caminho, versão)
        """
        
        # Tentar comando direto primeiro
        try:
            result = subprocess.run(["tesseract", "--version"], 
                                  capture_output=True, text=True, check=True)
            version = result.stdout.split('\n')[0]
            return True, "tesseract", version
        except (subprocess.CalledProcessError, FileNotFoundError):
            pass
        
        # Tentar encontrar em locais comuns
        common_paths = [
            r"C:\Program Files\Tesseract-OCR\tesseract.exe",
            r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
            r"C:\Tesseract-OCR\tesseract.exe"
        ]
        
        for path in common_paths:
            if Path(path).exists():
                try:
                    result = subprocess.run([path, "--version"], 
                                          capture_output=True, text=True, check=True)
                    version = result.stdout.split('\n')[0]
                    return True, path, version
                except Exception:
                    continue
        
        return False, None, None
    
    @staticmethod
    def configure_pytesseract(tesseract_path: str) -> None:
        """Configura pytesseract com o caminho encontrado"""
        try:
            import pytesseract
            pytesseract.pytesseract.tesseract_cmd = tesseract_path
        except ImportError:
            pass  # pytesseract será instalado depois