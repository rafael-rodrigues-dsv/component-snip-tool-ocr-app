# 📁 Scripts Python Organizados

Scripts Python organizados por funcionalidade, executados automaticamente pelo main.py.

## 📂 Estrutura

```
scripts/
├── install/main.py          # Instalação de dependências
├── execute/main.py          # Execução da aplicação OCR com hotkey
├── cleanup/main.py          # Limpeza de arquivos temporários
├── tesseract_check/main.py  # Verificação do Tesseract OCR
└── venv_setup/main.py       # Configuração do ambiente virtual
```

## 🔄 Fluxo Automático

O `main.py` principal executa os scripts nesta ordem:

1. **🧹 Cleanup** - Remove arquivos temporários
2. **📦 Install** - Instala dependências se necessário
3. **🔍 Tesseract Check** - Verifica instalação do Tesseract
4. **🚀 Execute** - Inicia app em modo background com hotkey

## 🎯 Modo de Operação

### 🔄 Execução Contínua (v1.1.0+)
- **Background**: App roda continuamente aguardando hotkey
- **Hotkey**: Ctrl+Shift+O dispara OCR instantaneamente
- **Configurável**: Personalize a tecla no `application.yaml`
- **Eficiente**: Baixo consumo quando inativo

## 🎯 Plug and Play

- Todos os scripts são executados automaticamente
- Não requer intervenção manual
- Gerenciamento inteligente de dependências