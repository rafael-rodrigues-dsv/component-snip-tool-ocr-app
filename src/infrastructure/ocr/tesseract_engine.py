"""
Engine OCR usando Tesseract (versão simplificada)
"""

import pytesseract
from PIL import Image, ImageEnhance
from typing import List
import subprocess
from pathlib import Path

from domain.models.text_extraction_model import TextExtractionResult, TextBlock
from domain.models.image_model import ImageModel

class TesseractEngine:
    """Engine OCR usando Tesseract"""
    
    def __init__(self):
        self.languages = 'por+eng'
        self._configure_tesseract_path()
    
    def _configure_tesseract_path(self):
        """Configura caminho do Tesseract automaticamente"""
        
        # Tentar comando direto primeiro
        try:
            subprocess.run(["tesseract", "--version"], 
                          capture_output=True, check=True)
            return  # Já está no PATH
        except (subprocess.CalledProcessError, FileNotFoundError):
            pass
        
        # Procurar em locais comuns
        common_paths = [
            r"C:\Program Files\Tesseract-OCR\tesseract.exe",
            r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
            r"C:\Tesseract-OCR\tesseract.exe"
        ]
        
        for path in common_paths:
            if Path(path).exists():
                pytesseract.pytesseract.tesseract_cmd = path
                return
        
        raise Exception("Tesseract não encontrado no sistema")
        
    def extract_text(self, image: ImageModel) -> TextExtractionResult:
        """Extrai texto da imagem usando Tesseract"""
        
        try:
            # Converter ImageModel para PIL Image
            pil_image = image.to_pil_image()
            
            # Pré-processar imagem
            processed_image = self._preprocess_image(pil_image)
            
            # Extrair texto com dados detalhados
            data = pytesseract.image_to_data(processed_image, lang=self.languages, output_type=pytesseract.Output.DICT)
            
            # Processar resultados
            text_blocks = self._process_tesseract_data(data)
            
            # Texto completo
            full_text = pytesseract.image_to_string(processed_image, lang=self.languages)
            
            from datetime import datetime
            import time
            
            return TextExtractionResult(
                raw_text=full_text.strip(),
                formatted_text=full_text.strip(),
                text_blocks=text_blocks,
                extraction_time=datetime.now(),
                processing_duration=0.1,
                confidence_avg=self._calculate_average_confidence(text_blocks)
            )
            
        except Exception as e:
            raise Exception(f"Erro no Tesseract OCR: {e}")
    
    def _preprocess_image(self, image: Image.Image) -> Image.Image:
        """Pré-processa imagem usando PIL"""
        
        # Converter para escala de cinza
        if image.mode != 'L':
            gray_image = image.convert('L')
        else:
            gray_image = image
        
        # Melhorar contraste
        enhancer = ImageEnhance.Contrast(gray_image)
        enhanced = enhancer.enhance(1.5)
        
        return enhanced
    
    def _process_tesseract_data(self, data: dict) -> List[TextBlock]:
        """Processa dados do Tesseract em TextBlocks"""
        
        text_blocks = []
        
        for i in range(len(data['text'])):
            text = data['text'][i].strip()
            conf = int(data['conf'][i])
            
            if text and conf > 30:
                text_block = TextBlock(
                    text=text,
                    confidence=conf / 100.0,
                    bbox=(
                        data['left'][i],
                        data['top'][i],
                        data['width'][i],
                        data['height'][i]
                    )
                )
                text_blocks.append(text_block)
        
        return text_blocks
    
    def _calculate_average_confidence(self, text_blocks: List[TextBlock]) -> float:
        """Calcula confiança média"""
        
        if not text_blocks:
            return 0.0
        
        total_confidence = sum(block.confidence for block in text_blocks)
        return total_confidence / len(text_blocks)