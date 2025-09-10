"""
Modelo de domínio para representar imagens capturadas
"""

from dataclasses import dataclass
from typing import Optional
from PIL import Image
import io

@dataclass
class ImageModel:
    """Modelo que representa uma imagem capturada"""
    
    image_data: bytes
    width: int
    height: int
    format: str = "PNG"
    
    @classmethod
    def from_pil_image(cls, pil_image: Image.Image) -> 'ImageModel':
        """Cria ImageModel a partir de PIL Image"""
        
        # Converter para bytes
        img_byte_arr = io.BytesIO()
        pil_image.save(img_byte_arr, format='PNG')
        img_byte_arr = img_byte_arr.getvalue()
        
        return cls(
            image_data=img_byte_arr,
            width=pil_image.width,
            height=pil_image.height,
            format="PNG"
        )
    
    def to_pil_image(self) -> Image.Image:
        """Converte para PIL Image"""
        return Image.open(io.BytesIO(self.image_data))
    
    @property
    def size_mb(self) -> float:
        """Retorna tamanho da imagem em MB"""
        return len(self.image_data) / (1024 * 1024)