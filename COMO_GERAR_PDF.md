# 📄 Como Converter o Relatório para PDF

## 🎯 Objetivo

Converter o arquivo `RELATORIO_TECNICO.md` (Markdown) em um PDF profissional formatado, pronto para entrega.

---

## ✅ OPÇÃO 1: Pandoc (Recomendado - Melhor Qualidade)

### Requisitos:
- Pandoc instalado
- LaTeX (para PDF de alta qualidade)

### Instalação:

**Windows:**
```powershell
# Instalar Pandoc
winget install JohnMacFarlane.Pandoc

# Instalar MiKTeX (LaTeX)
winget install MiKTeX.MiKTeX
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install pandoc texlive-latex-base texlive-fonts-recommended texlive-fonts-extra
```

**macOS:**
```bash
brew install pandoc
brew install --cask mactex
```

### Comando de Conversão:

```bash
# Navegue até a pasta do projeto
cd ProjFinalEmbarcados

# Converta Markdown → PDF
pandoc RELATORIO_TECNICO.md -o RELATORIO_TECNICO.pdf \
  --pdf-engine=xelatex \
  --toc \
  --toc-depth=3 \
  --number-sections \
  -V geometry:margin=2.5cm \
  -V fontsize=11pt \
  -V documentclass=article \
  -V colorlinks=true \
  -V linkcolor=blue
```

**Explicação dos parâmetros:**
- `--pdf-engine=xelatex`: Usa XeLaTeX (suporta Unicode)
- `--toc`: Gera sumário automático
- `--toc-depth=3`: Sumário até nível 3 (###)
- `--number-sections`: Numera seções automaticamente
- `-V geometry:margin=2.5cm`: Margens de 2.5cm
- `-V fontsize=11pt`: Fonte tamanho 11
- `-V colorlinks=true`: Links em cor (não caixa ao redor)

### Verificar Resultado:

```bash
# Ver informações do PDF gerado
file RELATORIO_TECNICO.pdf

# Abrir PDF (Windows)
start RELATORIO_TECNICO.pdf

# Abrir PDF (Linux)
xdg-open RELATORIO_TECNICO.pdf

# Abrir PDF (macOS)
open RELATORIO_TECNICO.pdf
```

---

## ✅ OPÇÃO 2: VS Code + Markdown PDF Extension

### Requisitos:
- Visual Studio Code
- Extensão "Markdown PDF"

### Instalação:

1. Abra VS Code
2. Vá em Extensions (Ctrl+Shift+X)
3. Procure por "Markdown PDF"
4. Instale a extensão de yzane

### Conversão:

1. Abra `RELATORIO_TECNICO.md` no VS Code
2. Pressione `Ctrl+Shift+P`
3. Digite "Markdown PDF: Export (pdf)"
4. Aguarde a conversão
5. PDF será salvo na mesma pasta

**Vantagens:**
- Mais simples (interface gráfica)
- Não precisa instalar LaTeX

**Desvantagens:**
- Qualidade inferior ao Pandoc
- Menos opções de customização

---

## ✅ OPÇÃO 3: Typora (Editor Pago mas Profissional)

### Requisitos:
- Typora (editor Markdown)
- Licença: ~$15 USD (teste gratuito disponível)

### Site:
https://typora.io/

### Conversão:

1. Abra `RELATORIO_TECNICO.md` no Typora
2. Menu: File → Export → PDF
3. Escolha opções de estilo
4. Salve o PDF

**Vantagens:**
- Interface WYSIWYG (o que você vê é o que você obtém)
- Exportação muito bonita
- Temas customizáveis

**Desvantagens:**
- Pago (após trial)

---

## ✅ OPÇÃO 4: Dillinger (Online - Sem Instalação)

### Site:
https://dillinger.io/

### Procedimento:

1. Acesse https://dillinger.io/
2. Cole o conteúdo de `RELATORIO_TECNICO.md`
3. Clique em "Export as" → PDF
4. Baixe o arquivo

**Vantagens:**
- Sem instalação
- Funciona em qualquer sistema
- Rápido

**Desvantagens:**
- Formatação básica
- Sem controle fino de layout
- Precisa de internet

---

## 📋 CHECKLIST PRÉ-CONVERSÃO

Antes de converter, verifique:

- [ ] Seções 1-10 estão completas
- [ ] Seu nome está no cabeçalho (linha 4-5)
- [ ] Dados experimentais preenchidos
- [ ] Tabelas formatadas corretamente
- [ ] Não há placeholders `[preencher]` ou `[inserir]`
- [ ] Imagens referenciadas existem (se houver)
- [ ] Equações matemáticas estão corretas
- [ ] Códigos estão com syntax highlighting apropriado
- [ ] Referências bibliográficas completas

---

## 🎨 CUSTOMIZAÇÃO DO PDF (Pandoc Avançado)

### Adicionar Capa Personalizada:

Crie um arquivo `capa.tex`:

```latex
\begin{titlepage}
\centering
\vspace*{2cm}

{\Huge\bfseries Girassol Robótico\par}
\vspace{0.5cm}
{\Large Sistema de Rastreamento de Luz\par}
\vspace{1cm}
{\large Mini-Projeto EA701 - Sistemas Embarcados\par}

\vfill

{\large\itshape [Seu Nome]\\[0.3cm] RA: [Seu RA]\par}
\vfill

{\large UNICAMP - FEEC\par}
{\large Novembro 2024\par}

\end{titlepage}
```

E use:
```bash
pandoc RELATORIO_TECNICO.md -o RELATORIO_TECNICO.pdf \
  --pdf-engine=xelatex \
  --include-before-body=capa.tex \
  --toc \
  --number-sections
```

### Adicionar Cabeçalho e Rodapé:

```bash
pandoc RELATORIO_TECNICO.md -o RELATORIO_TECNICO.pdf \
  --pdf-engine=xelatex \
  -V header-includes="\usepackage{fancyhdr} \pagestyle{fancy}" \
  -V header-includes="\fancyhead[L]{EA701 - Sistemas Embarcados}" \
  -V header-includes="\fancyhead[R]{Girassol Robótico}" \
  -V header-includes="\fancyfoot[C]{\thepage}"
```

### Mudar Fonte:

```bash
pandoc RELATORIO_TECNICO.md -o RELATORIO_TECNICO.pdf \
  --pdf-engine=xelatex \
  -V mainfont="Times New Roman" \
  -V sansfont="Arial" \
  -V monofont="Courier New"
```

---

## 🔧 SOLUÇÃO DE PROBLEMAS

### Erro: "pandoc: command not found"
**Solução:** Instale o Pandoc (ver seção de instalação acima)

### Erro: "xelatex not found"
**Solução:** Instale LaTeX (MiKTeX no Windows, texlive no Linux)

### PDF gerado mas sem formatação matemática
**Solução:** Use `--pdf-engine=xelatex` em vez de `pdflatex`

### Imagens não aparecem no PDF
**Solução:** Use caminhos absolutos ou relativos corretos para imagens

### Tabelas quebradas no PDF
**Solução:** Use `--wrap=none` ou reformate tabelas para serem mais estreitas

### Caracteres especiais (ã, ç, é) aparecem errados
**Solução:** Use `--pdf-engine=xelatex` que tem suporte Unicode completo

---

## 📊 QUALIDADE DO PDF GERADO

### Pandoc + XeLaTeX:
- ✅ Qualidade: **Excelente** (profissional)
- ✅ Formatação: **Completa** (LaTeX)
- ✅ Equações: **Perfeitas** (MathJax/KaTeX)
- ✅ Tabelas: **Bem formatadas**
- ⚠️ Complexidade: Média (requer instalação)

### VS Code Extension:
- ✅ Qualidade: **Boa**
- ✅ Formatação: **Adequada**
- ⚠️ Equações: **Básica** (pode ter problemas)
- ✅ Tabelas: **Boas**
- ✅ Complexidade: Baixa (fácil de usar)

### Dillinger Online:
- ⚠️ Qualidade: **Razoável**
- ⚠️ Formatação: **Básica**
- ❌ Equações: **Limitada**
- ⚠️ Tabelas: **Simples**
- ✅ Complexidade: Muito baixa (só colar texto)

---

## 🎯 RECOMENDAÇÃO FINAL

**Para entrega acadêmica:** Use **Pandoc + XeLaTeX**
- Melhor qualidade
- Formatação profissional
- Aceito universalmente

**Para visualização rápida:** Use **VS Code Extension**
- Rápido
- Fácil
- Suficiente para revisão

---

## 📝 EXEMPLO COMPLETO DE SCRIPT

Crie um arquivo `gerar_pdf.sh` (Linux/macOS) ou `gerar_pdf.bat` (Windows):

**Linux/macOS (gerar_pdf.sh):**
```bash
#!/bin/bash

echo "Gerando PDF do Relatório Técnico..."

pandoc RELATORIO_TECNICO.md \
  -o "RELATORIO_TECNICO_$(date +%Y%m%d).pdf" \
  --pdf-engine=xelatex \
  --toc \
  --toc-depth=3 \
  --number-sections \
  -V geometry:margin=2.5cm \
  -V fontsize=11pt \
  -V documentclass=article \
  -V colorlinks=true \
  -V linkcolor=blue \
  -V urlcolor=blue \
  --highlight-style=tango

echo "PDF gerado com sucesso!"
ls -lh RELATORIO_TECNICO_*.pdf
```

**Windows (gerar_pdf.bat):**
```batch
@echo off
echo Gerando PDF do Relatorio Tecnico...

pandoc RELATORIO_TECNICO.md ^
  -o RELATORIO_TECNICO_%date:~-4,4%%date:~-10,2%%date:~-7,2%.pdf ^
  --pdf-engine=xelatex ^
  --toc ^
  --toc-depth=3 ^
  --number-sections ^
  -V geometry:margin=2.5cm ^
  -V fontsize=11pt ^
  -V documentclass=article ^
  -V colorlinks=true ^
  -V linkcolor=blue

echo PDF gerado com sucesso!
dir RELATORIO_TECNICO_*.pdf
```

Tornar executável (Linux/macOS):
```bash
chmod +x gerar_pdf.sh
./gerar_pdf.sh
```

Executar (Windows):
```cmd
gerar_pdf.bat
```

---

## 🚀 RESULTADO FINAL

Após conversão, você terá:

**Arquivo:** `RELATORIO_TECNICO.pdf`

**Conteúdo:**
- Capa com título e autores
- Sumário automático (3 níveis)
- Seções numeradas automaticamente
- Tabelas bem formatadas
- Código com syntax highlighting
- Equações matemáticas renderizadas
- Links clicáveis
- ~18-25 páginas profissionais

**Tamanho estimado:** 500 KB - 2 MB (dependendo de imagens)

---

**Bom trabalho! 🎓**
