"""
Serviço de domínio para processamento e formatação de texto
"""

import re
from typing import List

class TextProcessingService:
    """Serviço responsável por processar e formatar texto extraído"""
    
    @staticmethod
    def format_extracted_text(raw_text: str) -> str:
        """
        Formata texto extraído aplicando regras de limpeza e formatação
        
        Args:
            raw_text: Texto bruto extraído do OCR
            
        Returns:
            Texto formatado e limpo
        """
        if not raw_text or not raw_text.strip():
            return ""
        
        text = raw_text
        
        # 1. Remover caracteres inválidos mas manter formatação
        # Manter: letras, números, espaços, quebras de linha, pontuação básica, bullets
        text = re.sub(r'[^\w\s\n\r.,;:!?()\[\]{}"\'-•‣◦▪▫●○·*+À-ÿ]', '', text)
        
        # 2. Normalizar quebras de linha
        text = re.sub(r'\r\n|\r', '\n', text)
        
        # 3. Limpar espaços excessivos mas manter indentação
        lines = []
        for line in text.split('\n'):
            # Preservar espaços iniciais (indentação)
            leading_spaces = len(line) - len(line.lstrip())
            cleaned_line = re.sub(r' {2,}', ' ', line.strip())
            if cleaned_line:
                lines.append(' ' * min(leading_spaces, 8) + cleaned_line)
            else:
                lines.append('')
        
        text = '\n'.join(lines)
        
        # 4. Remover linhas vazias excessivas (máximo 2 consecutivas)
        text = re.sub(r'\n{3,}', '\n\n', text)
        
        # 5. Trim geral
        text = text.strip()
        
        return text
    
    @staticmethod
    def clean_ocr_artifacts(text: str) -> str:
        """
        Remove artefatos comuns do OCR mantendo formatação
        
        Args:
            text: Texto a ser limpo
            
        Returns:
            Texto sem artefatos
        """
        if not text:
            return ""
        
        # Corrigir caracteres mal interpretados pelo OCR
        replacements = {
            'rn': 'm',   # OCR confunde 'rn' com 'm'
            'ção': 'ção',  # Normalizar acentos
            'áção': 'ação',
            'éção': 'eção',
        }
        
        # Aplicar correções
        for old, new in replacements.items():
            text = text.replace(old, new)
        
        # Normalizar bullets para formato padrão
        bullet_patterns = [
            (r'[\u2022\u2023\u25e6\u25aa\u25ab\u25cf\u25cb\u00b7\*\+]', '•'),  # Normalizar bullets
            (r'^(\s*)•(\s*)', r'\1• '),  # Espaço após bullet
        ]
        
        for pattern, replacement in bullet_patterns:
            text = re.sub(pattern, replacement, text, flags=re.MULTILINE)
        
        return text
    
    @staticmethod
    def validate_text_quality(text: str) -> bool:
        """
        Valida se o texto extraído tem qualidade mínima
        
        Args:
            text: Texto a ser validado
            
        Returns:
            True se o texto tem qualidade aceitável
        """
        if not text or len(text.strip()) < 3:
            return False
        
        # Verificar se tem pelo menos algumas letras
        letter_count = len(re.findall(r'[a-zA-ZÀ-ÿ]', text))
        total_chars = len(text.strip())
        
        if total_chars == 0:
            return False
        
        # Pelo menos 30% deve ser letras
        letter_ratio = letter_count / total_chars
        return letter_ratio >= 0.3
    
    @staticmethod
    def extract_meaningful_lines(text: str) -> List[str]:
        """
        Extrai apenas linhas com conteúdo significativo
        
        Args:
            text: Texto completo
            
        Returns:
            Lista de linhas significativas
        """
        if not text:
            return []
        
        lines = text.split('\n')
        meaningful_lines = []
        
        for line in lines:
            line = line.strip()
            
            # Pular linhas muito curtas ou só com símbolos
            if len(line) < 2:
                continue
            
            # Verificar se tem conteúdo textual
            if re.search(r'[a-zA-ZÀ-ÿ]', line):
                meaningful_lines.append(line)
        
        return meaningful_lines