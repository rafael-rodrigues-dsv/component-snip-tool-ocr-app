# 📥 Como Instalar Tesseract OCR

## 🪟 Windows

### Opção 1: Instalador Oficial
1. Acesse: https://github.com/UB-Mannheim/tesseract/wiki
2. Baixe: `tesseract-ocr-w64-setup-5.3.3.20231005.exe`
3. Execute o instalador como administrador
4. Mantenha o caminho padrão: `C:\Program Files\Tesseract-OCR`
5. Reinicie o terminal

### Opção 2: Chocolatey
```cmd
choco install tesseract
```

### Opção 3: Scoop
```cmd
scoop install tesseract
```

## ✅ Verificar Instalação

Abra o terminal e digite:
```cmd
tesseract --version
```

Deve mostrar algo como:
```
tesseract 5.3.3
```

## 🔧 Solução de Problemas

**Erro "tesseract is not installed":**
- Reinicie o terminal após instalação
- Verifique se está no PATH do sistema
- Execute como administrador se necessário

**PATH manual (se necessário):**
1. Adicione ao PATH: `C:\Program Files\Tesseract-OCR`
2. Reinicie o terminal

## 🎯 Pronto!

Após instalar, execute novamente:
```cmd
iniciar_ocr_simples.bat
```

### 🚀 Como Usar

1. **Execute o .bat** - App inicia em background
2. **Pressione Ctrl+Shift+O** - Dispara captura de tela
3. **Selecione área** - Arraste para selecionar texto
4. **Aguarde OCR** - Texto é extraído automaticamente
5. **Salve arquivo** - Escolha local para salvar .txt

> 📝 **Dica**: Personalize a tecla de atalho editando `hotkey` no arquivo `src/resources/application.yaml`