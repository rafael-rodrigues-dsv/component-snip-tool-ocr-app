"""
Automação do Windows para captura de tela e clipboard
"""

import time
import pyautogui
from PIL import Image, ImageGrab
from typing import Optional
import io

from domain.models.image_model import ImageModel
from infrastructure.logging.structured_logger import StructuredLogger

class WindowsAutomation:
    """Classe responsável pela automação do Windows"""
    
    def __init__(self):
        self.logger = StructuredLogger("WindowsAutomation")
        
        # Configurar pyautogui
        pyautogui.FAILSAFE = True  # Mover mouse para canto superior esquerdo para parar
        pyautogui.PAUSE = 0.1      # Pausa entre comandos
    
    def trigger_screen_snip(self) -> bool:
        """
        Dispara o atalho Win+Shift+S para captura de tela
        
        Returns:
            True se comando foi executado
        """
        try:
            self.logger.info("⌨️ Executando Win+Shift+S...")
            
            # Limpar clipboard antes
            self.clear_clipboard()
            
            # Usar subprocess para executar comando mais direto
            import subprocess
            import os
            
            # Tentar método 1: SendKeys via PowerShell
            try:
                cmd = 'powershell -Command "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait(\"%{+s}\")"'
                subprocess.run(cmd, shell=True, check=True, capture_output=True)
                self.logger.info("👆 Ferramenta de captura ativada via PowerShell")
            except:
                # Método 2: pyautogui tradicional
                pyautogui.hotkey('win', 'shift', 's')
                self.logger.info("👆 Ferramenta de captura ativada via pyautogui")
            
            # Pausa para o sistema processar
            time.sleep(1.5)
            
            return True
            
        except Exception as e:
            self.logger.error(f"Erro ao executar Win+Shift+S: {e}")
            return False
    
    def get_clipboard_image(self) -> Optional[ImageModel]:
        """
        Obtém imagem do clipboard
        
        Returns:
            ImageModel se há imagem no clipboard, None caso contrário
        """
        try:
            # Tentar obter imagem do clipboard
            clipboard_image = ImageGrab.grabclipboard()
            
            if clipboard_image is None:
                return None
            
            # Verificar se é realmente uma imagem
            if not isinstance(clipboard_image, Image.Image):
                return None
            
            # Converter para ImageModel
            image_model = ImageModel.from_pil_image(clipboard_image)
            
            return image_model
            
        except Exception as e:
            self.logger.debug(f"Erro ao obter imagem do clipboard: {e}")
            return None
    
    def clear_clipboard(self) -> bool:
        """
        Limpa o clipboard
        
        Returns:
            True se limpeza foi bem-sucedida
        """
        try:
            import win32clipboard
            win32clipboard.OpenClipboard()
            win32clipboard.EmptyClipboard()
            win32clipboard.CloseClipboard()
            return True
        except ImportError:
            # Se win32clipboard não estiver disponível, pular limpeza
            return True
        except Exception as e:
            self.logger.error(f"Erro ao limpar clipboard: {e}")
            return False
    
    def wait_for_user_action(self, timeout: int = 30) -> bool:
        """
        Aguarda ação do usuário (pressionar Enter ou Esc)
        
        Args:
            timeout: Tempo limite em segundos
            
        Returns:
            True se usuário confirmou (Enter), False se cancelou (Esc) ou timeout
        """
        self.logger.info("👤 Pressione Enter para continuar ou Esc para cancelar...")
        
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            try:
                # Verificar se alguma tecla foi pressionada
                if pyautogui.keyDown('enter'):
                    return True
                elif pyautogui.keyDown('escape'):
                    return False
                
                time.sleep(0.1)
                
            except Exception:
                time.sleep(0.1)
        
        # Timeout
        self.logger.warning("⏰ Timeout aguardando ação do usuário")
        return False