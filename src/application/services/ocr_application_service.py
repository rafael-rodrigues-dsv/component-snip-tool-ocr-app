"""
Serviço de aplicação principal - Orquestra todo o fluxo OCR
"""

import time
import yaml
from pathlib import Path
from typing import Optional

from domain.models.image_model import ImageModel
from domain.models.text_extraction_model import TextExtractionResult
from domain.models.file_output_model import FileOutputModel
from domain.services.text_processing_service import TextProcessingService

from infrastructure.automation.windows_automation import WindowsAutomation
from infrastructure.ocr.tesseract_engine import TesseractEngine
from infrastructure.storage.file_manager import FileManager
from infrastructure.logging.structured_logger import StructuredLogger

class OCRApplicationService:
    """Serviço principal que orquestra todo o fluxo de OCR"""
    
    def __init__(self):
        self.logger = StructuredLogger("OCRApp")
        self.windows_automation = WindowsAutomation()
        self.ocr_engine = TesseractEngine()
        self.file_manager = FileManager()
        self.text_processor = TextProcessingService()
        self.config = self._load_config()
    
    def _load_config(self) -> dict:
        """Carrega configurações do arquivo YAML"""
        config_path = Path(__file__).parent.parent.parent / "resources" / "application.yaml"
        with open(config_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    
    def get_hotkey(self) -> str:
        """Retorna a tecla de atalho configurada"""
        return self.config.get('automation', {}).get('hotkey', 'ctrl+shift+o')
    
    def execute_ocr_capture(self) -> bool:
        """
        Executa captura e OCR quando chamado por hotkey
        
        Returns:
            True se executado com sucesso
        """
        try:
            self.logger.info("🚀 Executando OCR via hotkey...")
            return self.execute_ocr_workflow()
        except Exception as e:
            self.logger.error(f"❌ Erro na execução via hotkey: {e}")
            return False
    
    def execute_ocr_workflow(self) -> bool:
        """
        Executa o fluxo completo de OCR:
        1. Dispara Win+Shift+S
        2. Aguarda captura do usuário
        3. Extrai texto da imagem
        4. Formata texto
        5. Salva arquivo
        
        Returns:
            True se executado com sucesso
        """
        try:
            self.logger.info("🚀 Iniciando fluxo de OCR...")
            
            # 1. Disparar captura de tela
            self.logger.info("📸 Disparando Win+Shift+S...")
            self.windows_automation.trigger_screen_snip()
            
            # 2. Aguardar usuário fazer a seleção
            self.logger.info("👤 Aguardando seleção do usuário...")
            self.logger.info("   ℹ️  Selecione a área da tela com o texto desejado")
            
            image = self._wait_for_clipboard_image()
            if not image:
                self.logger.error("❌ Nenhuma imagem capturada")
                return False
            
            self.logger.info(f"✅ Imagem capturada: {image.width}x{image.height} ({image.size_mb:.1f}MB)")
            
            # 3. Extrair texto da imagem
            self.logger.info("🔤 Extraindo texto da imagem...")
            extraction_result = self.ocr_engine.extract_text(image)
            
            if not extraction_result.has_text:
                self.logger.error("❌ Nenhum texto encontrado na imagem")
                return False
            
            self.logger.info(f"✅ Texto extraído: {extraction_result.word_count} palavras, "
                           f"confiança média: {extraction_result.confidence_avg:.1f}%")
            
            # 4. Processar e formatar texto
            self.logger.info("📝 Formatando texto...")
            formatted_text = self._process_extracted_text(extraction_result)
            
            # 5. Salvar arquivo
            self.logger.info("💾 Salvando arquivo...")
            output_file = self._save_text_file(formatted_text)
            
            if output_file:
                self.logger.info(f"✅ Arquivo salvo: {output_file.file_path}")
                self.logger.info(f"   📊 Tamanho: {output_file.file_size_kb:.1f}KB")
                return True
            else:
                self.logger.error("❌ Erro ao salvar arquivo")
                return False
                
        except Exception as e:
            self.logger.error(f"❌ Erro no fluxo OCR: {e}")
            return False
    
    def _wait_for_clipboard_image(self, timeout: int = 30) -> Optional[ImageModel]:
        """
        Aguarda imagem aparecer no clipboard
        
        Args:
            timeout: Tempo limite em segundos
            
        Returns:
            ImageModel se capturada, None caso contrário
        """
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            try:
                image = self.windows_automation.get_clipboard_image()
                if image:
                    return image
                
                time.sleep(0.5)  # Verificar a cada 500ms
                
            except Exception as e:
                self.logger.debug(f"Erro ao verificar clipboard: {e}")
                time.sleep(0.5)
        
        return None
    
    def _process_extracted_text(self, extraction_result: TextExtractionResult) -> str:
        """
        Processa e formata o texto extraído
        
        Args:
            extraction_result: Resultado da extração OCR
            
        Returns:
            Texto processado e formatado
        """
        # Aplicar formatação básica
        formatted_text = self.text_processor.format_extracted_text(extraction_result.raw_text)
        
        # Limpar artefatos do OCR
        cleaned_text = self.text_processor.clean_ocr_artifacts(formatted_text)
        
        # Validar qualidade
        if not self.text_processor.validate_text_quality(cleaned_text):
            self.logger.warning("⚠️ Qualidade do texto extraído pode estar baixa")
        
        return cleaned_text
    
    def _save_text_file(self, text: str) -> Optional[FileOutputModel]:
        """
        Salva texto em arquivo escolhido pelo usuário
        
        Args:
            text: Texto a ser salvo
            
        Returns:
            FileOutputModel se salvo com sucesso
        """
        try:
            # Gerar caminho automático
            file_path = self.file_manager.ask_save_location()
            if not file_path:
                self.logger.error("❌ Erro ao gerar caminho de salvamento")
                return None
            
            # Criar modelo de arquivo
            output_file = FileOutputModel(
                file_path=Path(file_path),
                content=text
            )
            
            # Salvar arquivo
            success = self.file_manager.save_text_file(output_file)
            
            if success:
                return output_file
            else:
                return None
                
        except Exception as e:
            self.logger.error(f"Erro ao salvar arquivo: {e}")
            return None