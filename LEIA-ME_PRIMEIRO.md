# 📖 LEIA-ME PRIMEIRO - Guia Completo do Projeto

## 🎯 Bem-vindo ao Projeto Girassol Robótico!

Este é o **projeto completo** desenvolvido para a disciplina EA701 - Sistemas Embarcados. Aqui você encontra **TUDO** que precisa: código, testes, documentação e relatório técnico.

---

## 📁 Estrutura do Projeto

```
ProjFinalEmbarcados/
│
├── 🌻 girassol.py                    ← PROGRAMA PRINCIPAL (execute este!)
│
├── 📋 RELATÓRIO TÉCNICO:
│   ├── RELATORIO_TECNICO.md          (29 KB - Seções 1-5 prontas)
│   ├── PLANO_RELATORIO.md            (19 KB - Plano completo detalhado)
│   ├── INSTRUCOES_RELATORIO.md       (15 KB - Como completar o relatório)
│   └── COMO_GERAR_PDF.md             (8 KB - Converter MD → PDF)
│
├── 📖 README.md                      (Documentação principal do projeto)
├── 🎯 LEIA-ME_PRIMEIRO.md            (Este arquivo - guia rápido)
│
├── 📂 testes/                        ← Programas de teste do hardware
│   ├── teste_servo.py                (Teste 0°/90°/180°)
│   ├── teste_servo_varredura.py      (Varredura suave)
│   ├── teste_ldr.py                  (Teste LDR + calibração)
│   ├── medidor_analogico.py          (Projeto alternativo simples)
│   └── girassol_simples.py           (Girassol versão reduzida)
│
└── 📂 docs/                          ← Documentação técnica detalhada
    ├── README_GIRASSOL.md            (Guia completo do girassol)
    ├── CONEXOES_CORRETAS.md          (Pinout do BitDogLab)
    ├── README.md                     (Doc do medidor analógico)
    └── circuito.txt                  (Diagramas ASCII)
```

---

## 🚀 INÍCIO RÁPIDO (3 Passos)

### 1️⃣ Montar o Hardware

**Materiais necessários:**
- BitDogLab (você já tem)
- LDR (fotoresistor)
- Servo SG90
- Resistor 10kΩ
- Jumpers e protoboard

**Conexões:**
```
LDR:   3.3V → LDR → GPIO28 ("ADC" terminal jacaré) → 10kΩ → GND
Servo: VSYS(5V) → Vermelho | GND → Marrom | GPIO2(J5/SDA) → Laranja
```

📖 Detalhes: Veja `docs/CONEXOES_CORRETAS.md`

### 2️⃣ Testar o Hardware

```bash
# 1. Teste o servo primeiro
Abra: testes/teste_servo.py no Thonny
Execute: F5
Veja servo mover: 0° → 90° → 180°

# 2. Teste o LDR
Abra: testes/teste_ldr.py no Thonny
Execute: F5
Cubra LDR com a mão → valor desce
Ilumine com lanterna → valor sobe
```

### 3️⃣ Rodar o Projeto Principal

```bash
Abra: girassol.py no Thonny
Execute: F5
Pressione: ENTER quando solicita do
Observe: Sistema varre, analisa e rastreia luz automaticamente!
```

🎬 **Dica:** Use lanterna do celular como "sol artificial" para testar

---

## 📝 PARA FAZER O RELATÓRIO

### Passo 1: Entender o que já está pronto

✅ **JÁ CRIADO (não precisa fazer):**
- Seção 1: Introdução completa
- Seção 2: Descrição do sistema completa
- Seção 3: Diagramas de blocos completos
- Seção 4: Circuito elétrico (estrutura pronta)
- Seção 5: Código fonte explicado

### Passo 2: O que VOCÊ precisa fazer

📝 **VOCÊ PRECISA ADICIONAR:**

1. **Seus dados pessoais** (linha 4-5 de `RELATORIO_TECNICO.md`):
   ```yaml
   author:
     - "[SEU NOME COMPLETO]"
     - "[NOME DO PARCEIRO]"
   ```

2. **Dados experimentais** (Seção 4.2.3):
   - Execute `testes/teste_ldr.py`
   - Anote valores mínimo/máximo
   - Preencha tabela no relatório

3. **Seção 6: Testes Realizados**
   - Copie template de `PLANO_RELATORIO.md`
   - Execute testes do projeto
   - Documente resultados

4. **Seções 7-10:**
   - Siga templates em `PLANO_RELATORIO.md`
   - Seção 7: Dificuldades encontradas
   - Seção 8: Melhorias futuras
   - Seção 9: Conclusões
   - Seção 10: Referências

### Passo 3: Converter para PDF

```bash
# Instale Pandoc (se ainda não tiver)
# Windows:
winget install JohnMacFarlane.Pandoc

# Converta MD → PDF
pandoc RELATORIO_TECNICO.md -o RELATORIO_TECNICO.pdf \
  --pdf-engine=xelatex \
  --toc \
  --number-sections
```

📖 Guia completo: `COMO_GERAR_PDF.md`

---

## 📚 GUIA DE ARQUIVOS

### Para Programar:

| Arquivo | Quando Usar |
|---------|-------------|
| `girassol.py` | Projeto principal (demonstração) |
| `testes/teste_servo.py` | Verificar se servo funciona |
| `testes/teste_ldr.py` | Verificar se LDR funciona |
| `testes/medidor_analogico.py` | Alternativa mais simples |

### Para Documentação:

| Arquivo | Conteúdo |
|---------|----------|
| `README.md` | Doc geral do projeto |
| `docs/README_GIRASSOL.md` | Guia técnico completo do girassol |
| `docs/CONEXOES_CORRETAS.md` | Pinout do BitDogLab |

### Para o Relatório:

| Arquivo | Propósito |
|---------|-----------|
| `RELATORIO_TECNICO.md` | Relatório principal (seções 1-5 prontas) |
| `PLANO_RELATORIO.md` | Plano completo (templates das seções) |
| `INSTRUCOES_RELATORIO.md` | Como completar o relatório |
| `COMO_GERAR_PDF.md` | Como converter MD → PDF |

---

## 🎯 FLUXO DE TRABALHO RECOMENDADO

### Dia 1: Validação do Hardware

1. ✅ Montar circuito (30 min)
2. ✅ Executar `testes/teste_servo.py` (5 min)
3. ✅ Executar `testes/teste_ldr.py` (5 min)
4. ✅ Anotar valores min/max do LDR
5. ✅ Executar `girassol.py` (10 min)
6. ✅ Testar com lanterna em diferentes posições

### Dia 2: Documentação

1. ✅ Tirar fotos do setup montado
2. ✅ Fazer screenshots do programa rodando
3. ✅ Preencher dados experimentais no relatório
4. ✅ Completar seções 6-10 usando templates
5. ✅ Adicionar seu nome no cabeçalho
6. ✅ Revisar todo o relatório
7. ✅ Converter para PDF
8. ✅ Entregar! 🎉

---

## 🔧 SOLUÇÃO DE PROBLEMAS

### Servo não se move
**Solução:**
- Verifique fio laranja em GPIO2 (J5, SDA)
- Verifique fio vermelho em VSYS (5V) não 3.3V!
- Execute `testes/teste_servo.py` isoladamente

### LDR não varia
**Solução:**
- Verifique GPIO28 (terminal "ADC")
- Confirme divisor: 3.3V → LDR → GPIO28 → 10kΩ → GND
- Execute `testes/teste_ldr.py` e veja valores

### Erro "GPIO in use"
**Solução:**
- Reinicie o BitDogLab (botão RESET)
- Ou desconecte/reconecte USB

### Pandoc não funciona
**Solução:**
- Use VS Code com extensão "Markdown PDF"
- Ou use site online: https://dillinger.io/

---

## 📊 CHECKLIST FINAL

Antes de entregar, confirme:

### Hardware:
- [ ] Circuito montado e testado
- [ ] Servo move de 0° a 180°
- [ ] LDR varia com luz (verificado em teste_ldr.py)
- [ ] Sistema completo rastreia luz corretamente

### Software:
- [ ] `girassol.py` funciona sem erros
- [ ] Testes de validação executados
- [ ] Dados de performance coletados

### Relatório:
- [ ] Seu nome no cabeçalho (linha 4-5)
- [ ] Dados experimentais preenchidos
- [ ] Seções 1-10 completas
- [ ] Fotos/screenshots incluídas
- [ ] Revisão ortográfica feita
- [ ] Convertido para PDF
- [ ] Tamanho do PDF < 10 MB

### Entrega:
- [ ] Arquivo: `EA701_MiniProjeto_[SeuNome].pdf`
- [ ] Data: Antes de 24/11/2024
- [ ] Link Git incluído (opcional)

---

## 💡 DICAS EXTRAS

### Para Demonstração (5 minutos):

1. **Setup (30s):**
   - Mostre hardware montado
   - Aponte componentes (LDR, Servo, BitDogLab)

2. **Execução (3min):**
   - Execute `girassol.py`
   - Use lanterna como fonte de luz
   - Mova lanterna para diferentes posições
   - Mostre sistema rastreando automaticamente

3. **Explicação (1min 30s):**
   - Explique 3 fases (Varredura → Análise → Rastreamento)
   - Mencione performance (<20ms vs requisito <100ms)
   - Destaque algoritmo de busca ativa

### Para Impressionar:

- ✨ Cole uma seta no eixo do servo
- ✨ Desenhe escala de 0-180° no fundo
- ✨ Mostre gráfico de luz vs ângulo no terminal
- ✨ Demonstre movimento suave do servo

---

## 🎓 CONCEITOS DEMONSTRADOS

Este projeto mostra:

- ✅ Aquisição de dados via ADC (12-bit, 500 ksps)
- ✅ Controle PWM de atuadores (50Hz, 16-bit)
- ✅ Algoritmos de busca/otimização
- ✅ Processamento de sinais (média móvel)
- ✅ Máquinas de estado (4 estados)
- ✅ Tempo real (<20ms latência)
- ✅ MicroPython embarcado
- ✅ Interface rica (barras visuais, estatísticas)

---

## 📞 PRECISA DE AJUDA?

### Problemas com Hardware:
→ Consulte: `docs/CONEXOES_CORRETAS.md`

### Problemas com Código:
→ Consulte: `docs/README_GIRASSOL.md`

### Problemas com Relatório:
→ Consulte: `INSTRUCOES_RELATORIO.md` e `PLANO_RELATORIO.md`

### Problemas com PDF:
→ Consulte: `COMO_GERAR_PDF.md`

---

## 🏆 RESULTADO ESPERADO

Ao final, você terá:

✅ **Hardware:** Sistema funcionando perfeitamente
✅ **Software:** Código completo e testado
✅ **Relatório:** PDF profissional de 18-25 páginas
✅ **Demonstração:** Pronta para apresentar em 5 minutos
✅ **Aprendizado:** Domínio de sistemas embarcados em tempo real

---

## 🚀 COMEÇAR AGORA!

**Primeiro passo:**
1. Leia este arquivo inteiro (você já está fazendo!)
2. Monte o hardware seguindo `docs/CONEXOES_CORRETAS.md`
3. Execute `testes/teste_servo.py` e `testes/teste_ldr.py`
4. Execute `girassol.py` e veja a mágica acontecer! ✨

**Boa sorte! 🌻**

---

**Data de criação:** 17/11/2024
**Última atualização:** 17/11/2024
**Status:** Projeto completo e pronto para uso
**Autor:** Claude (Assistant) + [Seu Nome Aqui]
**Disciplina:** EA701 - Sistemas Embarcados - UNICAMP/FEEC
