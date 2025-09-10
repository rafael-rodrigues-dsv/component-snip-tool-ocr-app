# 📁 Scripts Python Organizados

Scripts Python organizados por funcionalidade, executados automaticamente pelo main.py.

## 📂 Estrutura

```
scripts/
├── install/main.py          # Instalação de dependências
├── execute/main.py          # Execução da aplicação OCR
├── cleanup/main.py          # Limpeza de arquivos temporários
└── easyocr_setup/main.py    # Configuração e download do EasyOCR
```

## 🔄 Fluxo Automático

O `main.py` principal executa os scripts nesta ordem:

1. **🧹 Cleanup** - Remove arquivos temporários
2. **📦 Install** - Instala dependências se necessário
3. **🔧 EasyOCR Setup** - Configura EasyOCR e baixa modelos
4. **🚀 Execute** - Executa a aplicação OCR

## 🎯 Plug and Play

- Todos os scripts são executados automaticamente
- Não requer intervenção manual
- Gerenciamento inteligente de dependências