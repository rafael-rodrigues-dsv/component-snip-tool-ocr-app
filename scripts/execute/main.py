#!/usr/bin/env python3
import sys
from pathlib import Path

# Adicionar src ao path
src_path = Path(__file__).parent.parent.parent / "src"
sys.path.insert(0, str(src_path))

def execute_ocr_app():
    """Executa a aplicação OCR principal"""
    
    print("🚀 Iniciando aplicação OCR...")
    
    try:
        from infrastructure.logging.structured_logger import StructuredLogger
        from application.services.ocr_application_service import OCRApplicationService
        
        logger = StructuredLogger("OCRApp")
        
        logger.info("🤖 OCR SCREEN CAPTURE APP v1.0.0")
        logger.info("Iniciando aplicação de captura e OCR...")
        
        # Inicializar serviço principal
        ocr_service = OCRApplicationService()
        
        # Executar fluxo completo
        ocr_service.execute_ocr_workflow()
        
        logger.info("✅ Aplicação finalizada com sucesso!")
        return True
        
    except KeyboardInterrupt:
        print("⚠️ Aplicação interrompida pelo usuário")
        return True
    except Exception as e:
        print(f"❌ Erro na execução: {e}")
        return False

if __name__ == "__main__":
    success = execute_ocr_app()
    sys.exit(0 if success else 1)