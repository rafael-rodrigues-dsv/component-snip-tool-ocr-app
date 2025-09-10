#!/usr/bin/env python3
import os
from pathlib import Path

def cleanup_temp_files():
    """Remove arquivos temporários indesejados"""
    
    print("🧹 Limpando arquivos temporários...")
    
    # Diretório raiz do projeto
    root_path = Path(__file__).parent.parent.parent
    
    # Lista de arquivos temporários para remover
    temp_files = ["0.9.54", "1.7.0", "10.0.0", "4.8.0", "6.0", "1.21.0"]
    
    removed_count = 0
    
    for temp_file in temp_files:
        file_path = root_path / temp_file
        if file_path.exists():
            try:
                file_path.unlink()
                print(f"🗑️ Removido: {temp_file}")
                removed_count += 1
            except Exception as e:
                print(f"❌ Erro ao remover {temp_file}: {e}")
    
    if removed_count > 0:
        print(f"✅ {removed_count} arquivos temporários removidos!")
    else:
        print("✅ Nenhum arquivo temporário encontrado!")
    
    return True

if __name__ == "__main__":
    cleanup_temp_files()