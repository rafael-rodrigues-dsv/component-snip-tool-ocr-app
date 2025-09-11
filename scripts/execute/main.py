#!/usr/bin/env python3
import sys
from pathlib import Path

# Adicionar src ao path
src_path = Path(__file__).parent.parent.parent / "src"
sys.path.insert(0, str(src_path))

def execute_ocr_app():
    """Executa a aplicação OCR com hotkey listener"""
    
    print("🤖 OCR SCREEN CAPTURE APP v1.0.0")
    print("=" * 40)
    
    try:
        import keyboard
        from infrastructure.logging.structured_logger import StructuredLogger
        from application.services.ocr_application_service import OCRApplicationService
        
        logger = StructuredLogger("OCRApp")
        
        # Inicializar serviço principal
        ocr_service = OCRApplicationService()
        hotkey = ocr_service.get_hotkey()
        
        # Flag para evitar múltiplas execuções simultâneas
        processing = False
        
        def execute_ocr():
            nonlocal processing
            if processing:
                print("⚠️ OCR já está sendo executado...")
                return
            
            processing = True
            try:
                ocr_service.execute_ocr_capture()
            finally:
                processing = False
        
        logger.info(f"🎯 Aplicação iniciada. Pressione {hotkey} para capturar tela")
        print(f"🎯 Pressione {hotkey} para capturar tela")
        print("🛑 Pressione Ctrl+C para sair")
        
        # Registrar hotkey
        keyboard.add_hotkey(hotkey, execute_ocr)
        
        # Manter aplicação rodando
        keyboard.wait()
        
        return True
        
    except KeyboardInterrupt:
        print("\n⚠️ Aplicação encerrada pelo usuário")
        return True
    except Exception as e:
        print(f"❌ Erro na execução: {e}")
        return False

if __name__ == "__main__":
    success = execute_ocr_app()
    sys.exit(0 if success else 1)