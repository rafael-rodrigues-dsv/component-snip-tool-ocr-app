"""
Gerenciador de arquivos para salvar texto extraído
"""

import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path
from typing import Optional

from domain.models.file_output_model import FileOutputModel
from infrastructure.logging.structured_logger import StructuredLogger

class FileManager:
    """Gerenciador de operações de arquivo"""
    
    def __init__(self):
        self.logger = StructuredLogger("FileManager")
    
    def ask_save_location(self) -> Optional[str]:
        """
        Gera caminho automático na pasta output
        
        Returns:
            Caminho do arquivo gerado
        """
        try:
            # Criar pasta output se não existir
            output_dir = Path(__file__).parent.parent.parent.parent / "output"
            output_dir.mkdir(exist_ok=True)
            
            # Gerar nome do arquivo
            filename = self._generate_suggested_filename()
            file_path = output_dir / filename
            
            self.logger.info(f"📁 Salvando em: {file_path}")
            return str(file_path)
                
        except Exception as e:
            self.logger.error(f"Erro ao gerar caminho de salvamento: {e}")
            return None
    
    def save_text_file(self, file_output: FileOutputModel) -> bool:
        """
        Salva arquivo de texto
        
        Args:
            file_output: Modelo com dados do arquivo
            
        Returns:
            True se salvo com sucesso
        """
        try:
            # Criar diretório se não existir
            file_output.file_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Escrever arquivo
            with open(file_output.file_path, 'w', encoding=file_output.encoding) as f:
                f.write(file_output.content)
            
            self.logger.info(f"✅ Arquivo salvo: {file_output.file_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Erro ao salvar arquivo: {e}")
            return False
    
    def _generate_suggested_filename(self) -> str:
        """
        Gera nome sugerido para o arquivo
        
        Returns:
            Nome do arquivo sugerido
        """
        from datetime import datetime
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return f"texto_extraido_{timestamp}.txt"
    
    def validate_file_path(self, file_path: str) -> bool:
        """
        Valida se o caminho do arquivo é válido
        
        Args:
            file_path: Caminho a ser validado
            
        Returns:
            True se válido
        """
        try:
            path = Path(file_path)
            
            # Verificar se diretório pai existe ou pode ser criado
            if not path.parent.exists():
                try:
                    path.parent.mkdir(parents=True, exist_ok=True)
                except:
                    return False
            
            # Verificar se não é um diretório
            if path.exists() and path.is_dir():
                return False
            
            return True
            
        except Exception:
            return False
    
    def show_success_message(self, file_path: str):
        """
        Mostra mensagem de sucesso ao usuário
        
        Args:
            file_path: Caminho do arquivo salvo
        """
        try:
            root = tk.Tk()
            root.withdraw()
            
            messagebox.showinfo(
                "Sucesso",
                f"Texto extraído salvo com sucesso!\n\nLocal: {file_path}"
            )
            
            root.destroy()
            
        except Exception as e:
            self.logger.error(f"Erro ao mostrar mensagem: {e}")