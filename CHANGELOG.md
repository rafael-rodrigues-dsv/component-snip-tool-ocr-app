# 📋 CHANGELOG

## [1.1.0] - 2024-01-XX

### ✨ Novas Funcionalidades
- **🎯 Modo Background**: App roda continuamente em segundo plano
- **⌨️ Hotkey Global**: Ctrl+Shift+O para disparar OCR instantaneamente
- **🔧 Hotkey Configurável**: Personalize a tecla no `application.yaml`
- **🚫 Proteção Múltipla Execução**: Evita execuções simultâneas

### 🔄 Mudanças
- **Fluxo de Execução**: De execução única para modo contínuo
- **Inicialização**: App não executa OCR automaticamente ao iniciar
- **Controle**: Usuário controla quando executar via hotkey

### 📦 Dependências
- **Adicionado**: `keyboard>=1.13.0` para hotkeys globais

### 📝 Configuração
- **Novo parâmetro**: `automation.hotkey` no `application.yaml`

---

## [1.0.0] - 2024-01-XX

### 🎉 Lançamento Inicial
- **📸 Captura Win+Shift+S**: Automação da ferramenta nativa do Windows
- **🔤 OCR Tesseract**: Extração de texto com alta precisão
- **🌍 Multilíngue**: Suporte a português e inglês
- **📝 Formatação Inteligente**: Limpeza automática de artefatos OCR
- **💾 Salvamento Flexível**: Usuário escolhe local do arquivo
- **🏗️ Clean Architecture**: Estrutura modular e extensível
- **📊 Logging Estruturado**: Sistema completo de logs
- **⚙️ Configuração YAML**: Personalização via arquivo de configuração