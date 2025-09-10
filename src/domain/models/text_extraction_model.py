"""
Modelo de domínio para representar resultado da extração de texto
"""

from dataclasses import dataclass
from typing import List, Optional
from datetime import datetime

@dataclass
class TextBlock:
    """Representa um bloco de texto extraído"""
    
    text: str
    confidence: float
    bbox: Optional[tuple] = None  # (x1, y1, x2, y2)

@dataclass
class TextExtractionResult:
    """Resultado completo da extração de texto"""
    
    raw_text: str
    formatted_text: str
    text_blocks: List[TextBlock]
    extraction_time: datetime
    processing_duration: float  # segundos
    confidence_avg: float
    
    @property
    def has_text(self) -> bool:
        """Verifica se foi extraído algum texto"""
        return bool(self.raw_text.strip())
    
    @property
    def word_count(self) -> int:
        """Conta palavras no texto formatado"""
        return len(self.formatted_text.split())
    
    @property
    def line_count(self) -> int:
        """Conta linhas no texto formatado"""
        return len(self.formatted_text.splitlines())