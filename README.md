# 🤖 OCR SCREEN CAPTURE APP v1.0.0

Aplicação Python para captura de tela com **Win+Shift+S** e extração de texto usando **EasyOCR** com **Clean Architecture**.

## 📋 O que a Aplicação Faz

| Funcionalidade | Descrição |
|----------------|-----------|
| **⌨️ Automação Win+Shift+S** | Dispara automaticamente a ferramenta de captura do Windows |
| **👤 Seleção interativa** | Usuário seleciona área da tela com o texto desejado |
| **🔤 OCR avançado** | Extrai texto usando EasyOCR (Deep Learning) |
| **📝 Formatação inteligente** | Limpa e formata o texto extraído |
| **💾 Salvamento flexível** | Usuário escolhe onde salvar o arquivo .txt |
| **🌍 Multilíngue** | Suporta português e inglês |

## 🚀 Como Executar

### Execução Simples

```cmd
iniciar_ocr_simples.bat
```

### Fluxo de Uso

1. **🚀 Execute o robô** - Duplo clique no `.bat`
2. **📸 Captura automática** - Win+Shift+S é disparado automaticamente
3. **👤 Selecione a área** - Arraste para selecionar o texto na tela
4. **⏳ Processamento** - OCR extrai o texto automaticamente
5. **💾 Escolha local** - Diálogo para salvar o arquivo .txt
6. **✅ Pronto!** - Texto extraído salvo no local escolhido

## 🏗️ Arquitetura Clean Architecture

```
📁 OCRScreenApp/
├── 🔵 src/domain/                # CAMADA DE DOMÍNIO
│   ├── models/                   # Entidades e modelos
│   │   ├── image_model.py        # Modelo de imagem
│   │   ├── text_extraction_model.py # Resultado OCR
│   │   └── file_output_model.py  # Arquivo de saída
│   └── services/                 # Serviços de domínio
│       └── text_processing_service.py # Processamento de texto
├── 🟢 src/application/           # CAMADA DE APLICAÇÃO
│   └── services/                 # Orquestração
│       └── ocr_application_service.py # Serviço principal
├── 🟡 src/infrastructure/        # CAMADA DE INFRAESTRUTURA
│   ├── automation/               # Automação Windows
│   │   └── windows_automation.py # Win+Shift+S e clipboard
│   ├── ocr/                      # Engine OCR
│   │   └── easyocr_engine.py     # EasyOCR implementation
│   ├── storage/                  # Gerenciamento de arquivos
│   │   └── file_manager.py       # Salvamento de arquivos
│   └── logging/                  # Sistema de logging
│       └── structured_logger.py  # Logger estruturado
├── 📜 src/resources/             # Configurações
│   └── application.yaml          # Configuração principal
└── 🚀 main.py                    # Ponto de entrada
```

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Descrição | Versão |
|------------|-----------|--------|
| **Python** | Linguagem principal | 3.8+ |
| **EasyOCR** | Engine OCR com Deep Learning | ≥1.7.0 |
| **Pillow** | Manipulação de imagens | ≥10.0.0 |
| **PyAutoGUI** | Automação Windows | ≥0.9.54 |
| **OpenCV** | Processamento de imagem | ≥4.8.0 |
| **Tkinter** | Interface para salvar arquivo | Built-in |

## ⚡ Performance e Precisão

### 🎯 Precisão do OCR
- **Texto limpo**: 95-99% de precisão
- **Texto com ruído**: 80-90% de precisão
- **Idiomas**: Português e Inglês nativos
- **Confiança**: Métrica de confiança por bloco de texto

### ⏱️ Performance
- **Inicialização**: ~3-5s (primeira vez: download de modelos)
- **OCR por imagem**: ~2-5s (dependendo do tamanho)
- **Processamento**: Instantâneo
- **Salvamento**: Instantâneo

## 🔧 Configurações

Edite `src/resources/application.yaml` para personalizar:

```yaml
ocr:
  languages: ["pt", "en"]        # Idiomas suportados
  confidence_threshold: 0.3      # Confiança mínima
  
text_processing:
  min_text_length: 3            # Tamanho mínimo válido
  remove_ocr_artifacts: true    # Limpar artefatos OCR
  
automation:
  clipboard_check_interval: 0.5  # Intervalo de verificação
  user_action_timeout: 30       # Timeout do usuário
```

## 📝 Formato de Saída

- **Arquivo**: `.txt` com encoding UTF-8
- **Nome sugerido**: `texto_extraido_YYYYMMDD_HHMMSS.txt`
- **Conteúdo**: Texto limpo e formatado
- **Localização**: Escolhida pelo usuário via diálogo

## 🎯 Casos de Uso

- **📄 Documentos digitalizados** - Extrair texto de PDFs em imagem
- **📱 Screenshots de apps** - Copiar texto de aplicativos
- **🌐 Páginas web** - Extrair texto não selecionável
- **📊 Planilhas em imagem** - Digitalizar dados tabulares
- **📝 Anotações manuscritas** - OCR de texto manuscrito (limitado)

## 🔍 Troubleshooting

### Problemas Comuns

**❌ "Nenhuma imagem capturada"**
- Certifique-se de selecionar uma área após Win+Shift+S
- Aguarde alguns segundos após a seleção

**❌ "Nenhum texto encontrado"**
- Verifique se a imagem contém texto legível
- Tente capturar uma área menor e mais focada
- Certifique-se que o texto está em português ou inglês

**❌ "Erro ao inicializar EasyOCR"**
- Primeira execução baixa modelos (~200MB)
- Verifique conexão com internet
- Execute como administrador se necessário

## 📄 Licença

**Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)**

- ✅ Uso pessoal e educacional livre
- ✅ Modificação e redistribuição permitidas
- ❌ Uso comercial proibido
- 🛡️ Atribuição obrigatória