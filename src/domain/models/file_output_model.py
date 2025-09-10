"""
Modelo de domínio para representar arquivo de saída
"""

from dataclasses import dataclass
from pathlib import Path
from datetime import datetime
from typing import Optional

@dataclass
class FileOutputModel:
    """Modelo que representa um arquivo de saída"""
    
    file_path: Path
    content: str
    encoding: str = "utf-8"
    created_at: Optional[datetime] = None
    
    def __post_init__(self):
        """Inicialização após criação"""
        if self.created_at is None:
            self.created_at = datetime.now()
    
    @property
    def file_name(self) -> str:
        """Nome do arquivo"""
        return self.file_path.name
    
    @property
    def file_size_kb(self) -> float:
        """Tamanho do conteúdo em KB"""
        return len(self.content.encode(self.encoding)) / 1024
    
    @property
    def exists(self) -> bool:
        """Verifica se arquivo existe"""
        return self.file_path.exists()
    
    def get_suggested_filename(self) -> str:
        """Gera nome sugerido baseado na data/hora"""
        timestamp = self.created_at.strftime("%Y%m%d_%H%M%S")
        return f"texto_extraido_{timestamp}.txt"