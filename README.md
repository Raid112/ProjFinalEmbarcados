# 🌻 Girassol Robótico - Projeto Final EA701

**Sistema de Rastreamento Inteligente de Luz com Busca Ativa**

---

## 🎯 Sobre o Projeto

Sistema embarcado que simula o comportamento de um girassol real, buscando ativamente a fonte de luz mais intensa no ambiente. Utiliza algoritmo de varredura e otimização para encontrar e rastrear a posição de máxima luminosidade.

### Características Principais:
- ✅ Algoritmo de busca ativa (varredura 0° → 180°)
- ✅ Análise estatística de dados (min/max/média/contraste)
- ✅ Rastreamento e posicionamento automático
- ✅ Interface visual rica com barras e gráficos
- ✅ Resposta em tempo real (<100ms)
- ✅ Código MicroPython bem documentado

---

## 🚀 Quick Start

### 1. Hardware necessário:
- BitDogLab (RP2040/RP2350)
- LDR (sensor de luz)
- Servo SG90
- Resistor 10kΩ
- Jumpers e protoboard

### 2. Conexões:
```
LDR:   3.3V → LDR → GPIO28 (terminal "ADC") → 10kΩ → GND
Servo: VSYS(5V) → Vermelho | GND → Marrom | GPIO2(J5) → Laranja
```

### 3. Executar:
```bash
1. Abra girassol.py no Thonny
2. Pressione F5
3. Pressione ENTER
4. Aponte uma lanterna e veja a mágica! ✨
```

---

## 📁 Estrutura do Projeto

```
ProjFinalEmbarcados/
│
├── 🌻 girassol.py                    ← PROGRAMA PRINCIPAL (execute este!)
│
├── 📂 testes/                         ← Códigos auxiliares e testes
│   ├── medidor_analogico.py           (Projeto alternativo mais simples)
│   ├── girassol_simples.py            (Versão simplificada do girassol)
│   ├── teste_servo.py                 (Testa servo 0°/90°/180°)
│   ├── teste_servo_varredura.py       (Testa varredura suave)
│   └── teste_ldr.py                   (Testa LDR + calibração)
│
└── 📂 docs/                           ← Documentação completa
    ├── README_GIRASSOL.md             (Guia completo do projeto)
    ├── CONEXOES_CORRETAS.md           (Pinout detalhado do BitDogLab)
    ├── README.md                      (Doc do medidor analógico)
    └── circuito.txt                   (Diagramas ASCII dos circuitos)
```

---

## 🎮 Como Funciona

### Algoritmo em 3 Fases:

```
┌────────────────────────────────────────────────────────┐
│ FASE 1: 🔍 VARREDURA                                  │
├────────────────────────────────────────────────────────┤
│ - Servo varre de 0° a 180° (passo de 5°)             │
│ - Em cada ângulo: lê LDR (média de 3 amostras)       │
│ - Armazena todos os dados (ângulo, intensidade)      │
│ - Identifica ângulo de MÁXIMA luz                    │
└────────────────────────────────────────────────────────┘
                         ↓
┌────────────────────────────────────────────────────────┐
│ FASE 2: 📊 ANÁLISE                                    │
├────────────────────────────────────────────────────────┤
│ - Calcula: luz min/max, média, contraste             │
│ - Detecta regiões de alta intensidade (>80% max)     │
│ - Exibe estatísticas e barras visuais                │
└────────────────────────────────────────────────────────┘
                         ↓
┌────────────────────────────────────────────────────────┐
│ FASE 3: 🎯 RASTREAMENTO                               │
├────────────────────────────────────────────────────────┤
│ - Move SUAVEMENTE para ângulo de máxima luz          │
│ - Mantém posição por 5 segundos                      │
│ - Monitora luz continuamente (com countdown)         │
│ - Repete o ciclo                                      │
└────────────────────────────────────────────────────────┘
```

---

## 📊 Output Exemplo

```
╔════════════════════════════════════════════════════════════════╗
║  🌻 GIRASSOL ROBÓTICO - Sistema de Rastreamento de Luz        ║
╚════════════════════════════════════════════════════════════════╝

================================================================
🔍 FASE DE VARREDURA - Procurando fonte de luz...
================================================================
    0° │ 12456 ( 19.0%) │ █████░░░░░░░░░░░░░░░░░░░░░░░░░
    5° │ 15234 ( 23.2%) │ ██████░░░░░░░░░░░░░░░░░░░░░░░░
   ...
   85° │ 52341 ( 79.9%) │ ███████████████████████░░░░░░░ ◄── MÁXIMO!
   ...
----------------------------------------------------------------
✓ Varredura completa! Maior luz: 52341 (79.9%) no ângulo 85°
================================================================

================================================================
📊 ANÁLISE DOS DADOS
================================================================
  Luz MÍNIMA: 10234 (15.6%) no ângulo 180°
  Luz MÁXIMA: 52341 (79.9%) no ângulo 85°
  Contraste:  42107 (64.3%)
================================================================

================================================================
🌻 FASE DE RASTREAMENTO - Apontando para 85°
================================================================
  [ 5s] Ângulo: 85° │ Luz: 52456 (80.1%) │ ████████████████████████░░░
  [ 4s] Ângulo: 85° │ Luz: 52301 (79.8%) │ ███████████████████████░░░░
  ...
```

---

## 🧪 Testes Disponíveis

Antes de rodar o projeto principal, teste o hardware:

### 1. **Teste do Servo** (`testes/teste_servo.py`)
```bash
# Testa movimento básico: 0° → 90° → 180°
# Valida conexões e alimentação
```

### 2. **Teste do LDR** (`testes/teste_ldr.py`)
```bash
# Testa leitura do sensor de luz
# Fornece valores min/max para calibração
# Exibe barras visuais em tempo real
```

### 3. **Teste de Varredura** (`testes/teste_servo_varredura.py`)
```bash
# Varredura suave 0° → 180° → 0°
# Valida movimento contínuo
```

---

## 🎓 Aplicações Práticas

### 1. Rastreador Solar para Painéis Fotovoltaicos
- Aumenta eficiência em 30-40%
- Acompanha movimento do sol
- ROI em 2-3 anos

### 2. Sistema de Iluminação Natural
- Persianas inteligentes
- Redirecionadores de luz
- Economia de energia

### 3. Robótica Educacional
- Demonstração de algoritmos de busca
- Otimização e controle
- Sensores e atuadores

---

## 📚 Documentação Completa

### Para Detalhes Técnicos:
- **`docs/README_GIRASSOL.md`** - Guia completo do projeto
  - Algoritmo detalhado
  - Parâmetros configuráveis
  - Troubleshooting
  - Ideias de melhorias

### Para Conexões do Hardware:
- **`docs/CONEXOES_CORRETAS.md`** - Pinout do BitDogLab
  - Localização física dos GPIOs
  - Diagramas visuais
  - Testes de validação

### Para Circuitos:
- **`docs/circuito.txt`** - Diagramas ASCII
  - Divisor de tensão do LDR
  - Conexões do servo
  - Especificações técnicas

---

## 🛠️ Projeto Alternativo

Se preferir algo mais simples, temos o **Medidor Analógico de Luz**:

```bash
# Localização: testes/medidor_analogico.py
#
# Diferença: Servo segue luz CONTINUAMENTE (sem varredura)
# Mais simples: ~50 linhas vs ~250 linhas do girassol
# Ideal para: Primeira demonstração ou tempo limitado
```

---

## ⚙️ Configurações Ajustáveis

No arquivo `girassol.py` (linhas 39-50):

```python
# Varredura RÁPIDA (5 segundos):
SCAN_STEP = 10          # Passo maior
SCAN_DELAY_MS = 50      # Delay menor

# Varredura PRECISA (20 segundos):
SCAN_STEP = 2           # Passo menor
SCAN_DELAY_MS = 150     # Delay maior
SAMPLES_PER_ANGLE = 5   # Mais amostras

# Tempo de rastreamento:
TRACK_TIME_SEC = 5      # Segundos parado na posição
```

---

## 🎬 Dica para Demonstração

1. **Fixe uma lanterna** (celular) em suporte
2. **Posicione a ~30-50cm** do LDR
3. **Execute o programa**
4. **Mova a lanterna** para diferentes ângulos
5. **Observe** o servo "procurar" e "apontar" para a luz!

**Efeito visual:** Cole uma seta no eixo do servo e desenhe uma escala de 0-180° no fundo.

---

## 📝 Para o Relatório Técnico

### Destaques para Incluir:

1. **Algoritmo de Busca**
   - Pseudocódigo
   - Comparação com sistema reativo (medidor analógico)
   - Complexidade computacional

2. **Análise de Dados**
   - Gráficos de luz vs ângulo
   - Estatísticas (contraste, regiões de alta luz)
   - Screenshots do output

3. **Aplicação Prática**
   - Rastreadores solares comerciais
   - Eficiência energética
   - Impacto econômico e ambiental

4. **Performance**
   - Tempo de varredura
   - Precisão de rastreamento
   - Latência de resposta

---

## 📊 Métricas de Performance

| Métrica | Valor |
|---------|-------|
| Tempo de varredura | ~9 segundos (0-180° em passos de 5°) |
| Precisão de rastreamento | ±5° (limitado por SCAN_STEP) |
| Latência de leitura LDR | ~10µs por amostra |
| Amostras por ângulo | 3 (configurável) |
| Tempo total por ciclo | ~15 segundos |
| Resolução angular | 5° (configurável) |

---

## 🏆 Conceitos Demonstrados

- ✅ Algoritmos de busca e otimização
- ✅ Processamento de sinais (média, filtros)
- ✅ Máquinas de estado (3 fases)
- ✅ Controle PWM de atuadores
- ✅ Aquisição ADC de sensores
- ✅ Estruturação de código (funções modulares)
- ✅ Interface visual (barras, formatação)
- ✅ Análise estatística de dados

---

## 👥 Autores

**Disciplina:** EA701 - Sistemas Embarcados
**Instituição:** UNICAMP - FEEC
**Data:** Novembro 2024
**Linguagem:** MicroPython
**Hardware:** BitDogLab (RP2040/RP2350)

---

## 📞 Suporte

**Dúvidas sobre o código?**
- Leia os comentários no `girassol.py` (bem detalhados)
- Consulte `docs/README_GIRASSOL.md` (guia completo)

**Problemas com hardware?**
- Execute os testes em `testes/`
- Consulte `docs/CONEXOES_CORRETAS.md`

**Quer contribuir?**
- Este é um projeto educacional aberto
- Sugestões de melhorias são bem-vindas!

---

## 🚀 Melhorias Futuras

### v2 - Rastreamento Contínuo
- Monitora luz durante fase de rastreamento
- Re-varre se detectar mudança >X%

### v3 - Display OLED
- Gráfico da varredura no display interno
- Mostra ângulo e intensidade em tempo real

### v4 - Histórico e Predição
- Armazena posições anteriores
- Prediz próxima posição da luz
- Machine learning básico

### v5 - Duplo Eixo (Pan-Tilt)
- Adiciona segundo servo (vertical)
- Rastreamento 3D completo

---

**Bom projeto! 🌻🚀**

Para começar, execute `girassol.py` e veja a mágica acontecer!
