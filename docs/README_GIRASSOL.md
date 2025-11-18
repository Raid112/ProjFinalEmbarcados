# 🌻 Girassol Robótico - Sistema de Rastreamento de Luz

**Versão avançada do projeto com algoritmo de busca ativa**

---

## 🎯 Conceito

O **Girassol Robótico** simula o comportamento de um girassol real que segue o sol ao longo do dia. O sistema:

1. **VARRE** o ambiente de 0° a 180° procurando a fonte de luz mais intensa
2. **ANALISA** os dados coletados para encontrar o ponto de máxima luminosidade
3. **RASTREIA** movendo o servo para apontar para a fonte de luz
4. **MANTÉM** a posição por alguns segundos
5. **REPETE** o ciclo continuamente

---

## 🆚 Diferenças vs Medidor Analógico

| Característica | Medidor Analógico | Girassol Robótico |
|----------------|-------------------|-------------------|
| **Algoritmo** | Proporcional direto | Busca + otimização |
| **Movimento** | Segue luz continuamente | Varredura → Trava posição |
| **Complexidade** | Simples (~50 linhas) | Avançado (~250 linhas) |
| **Aplicação** | Indicador visual | Rastreador solar |
| **Conceito** | Sistema reativo | Sistema ativo |
| **Processamento** | Mapeamento linear | Análise de máximo |

---

## 📊 Algoritmo de Busca

```
Início do Ciclo
      ↓
┌─────────────────┐
│ FASE 1: VARREDURA│
├─────────────────┤
│ For angle = 0→180│
│   Move servo     │
│   Lê LDR         │
│   Armazena dados │
│   Se luz > max:  │
│     max = luz    │
│     best = angle │
└─────────────────┘
      ↓
┌─────────────────┐
│ FASE 2: ANÁLISE │
├─────────────────┤
│ Calcula:         │
│ - Luz mín/máx    │
│ - Contraste      │
│ - Regiões alta   │
└─────────────────┘
      ↓
┌─────────────────┐
│FASE 3:RASTREAMENTO│
├─────────────────┤
│ Move p/ best_angle│
│ Mantém por Xs    │
│ Monitora luz     │
└─────────────────┘
      ↓
    Repete
```

---

## 🎛️ Parâmetros Configuráveis

No arquivo `girassol.py`, você pode ajustar:

```python
# Parâmetros da varredura
SCAN_START = 0          # Ângulo inicial (0-180°)
SCAN_END = 180          # Ângulo final (0-180°)
SCAN_STEP = 5           # Incremento (maior = mais rápido)
SCAN_DELAY_MS = 100     # Delay entre leituras

# Parâmetros do rastreamento
TRACK_TIME_SEC = 5      # Tempo parado na posição
SAMPLES_PER_ANGLE = 3   # Média de leituras (reduz ruído)

# Parâmetros de movimento
MOVE_DELAY_MS = 20      # Suavidade do movimento
```

### Exemplo de Ajustes:

**Varredura rápida (5 segundos):**
```python
SCAN_STEP = 10          # Passo maior
SCAN_DELAY_MS = 50      # Delay menor
```

**Varredura precisa (20 segundos):**
```python
SCAN_STEP = 2           # Passo menor
SCAN_DELAY_MS = 150     # Delay maior
SAMPLES_PER_ANGLE = 5   # Mais amostras
```

---

## 📺 Output do Programa

### Exemplo de Execução:

```
╔════════════════════════════════════════════════════════════════════╗
║                                                                    ║
║   🌻 GIRASSOL ROBÓTICO - Sistema de Rastreamento de Luz           ║
║                                                                    ║
╚════════════════════════════════════════════════════════════════════╝

Projeto: Mini-Projeto EA701 - Sistemas Embarcados
Conceito: Algoritmo de busca ativa + rastreamento de fonte luminosa

Hardware:
  - LDR (GPIO28) → Terminal jacaré 'ADC'
  - Servo (GPIO2) → Conector J5 (SDA)

Pressione ENTER para iniciar...

╔════════════════════════════════════════════════════════════════════╗
║                           CICLO #1                                 ║
╚════════════════════════════════════════════════════════════════════╝

======================================================================
🔍 FASE DE VARREDURA - Procurando fonte de luz...
======================================================================
    0° │ 12456 ( 19.0%) │ █████░░░░░░░░░░░░░░░░░░░░░░░░░
    5° │ 15234 ( 23.2%) │ ██████░░░░░░░░░░░░░░░░░░░░░░░░
   10° │ 18901 ( 28.8%) │ ████████░░░░░░░░░░░░░░░░░░░░░░
   ...
   85° │ 52341 ( 79.9%) │ ███████████████████████░░░░░░░ ◄── MÁXIMO!
   90° │ 48123 ( 73.4%) │ █████████████████████░░░░░░░░░
   ...
  180° │ 10234 ( 15.6%) │ ████░░░░░░░░░░░░░░░░░░░░░░░░░░
----------------------------------------------------------------------
✓ Varredura completa!
  Maior luz encontrada: 52341 (79.9%)
  Melhor ângulo: 85°
======================================================================

======================================================================
📊 ANÁLISE DOS DADOS DA VARREDURA
======================================================================
  Total de pontos medidos: 37
  Luz MÍNIMA: 10234 ( 15.6%) no ângulo 180°
  Luz MÁXIMA: 52341 ( 79.9%) no ângulo 85°
  Luz MÉDIA:  28456 ( 43.4%)
  Contraste:  42107 ( 64.3%)

  Regiões com alta intensidade (>80% do máximo):
     80° → 51234 ( 78.2%)
     85° → 52341 ( 79.9%)
     90° → 50123 ( 76.5%)
======================================================================

======================================================================
🌻 FASE DE RASTREAMENTO - Apontando para 85°
======================================================================
Movendo para posição de máxima luz (85°)...
✓ Posicionado em 85°
Mantendo posição por 5 segundos...

  [ 5s] Ângulo:  85° │ Luz: 52456 ( 80.1%) │ ████████████████████████░░░░░░
  [ 4s] Ângulo:  85° │ Luz: 52301 ( 79.8%) │ ███████████████████████░░░░░░░
  [ 3s] Ângulo:  85° │ Luz: 52198 ( 79.7%) │ ███████████████████████░░░░░░░
  [ 2s] Ângulo:  85° │ Luz: 52423 ( 80.0%) │ ████████████████████████░░░░░░
  [ 1s] Ângulo:  85° │ Luz: 52267 ( 79.8%) │ ███████████████████████░░░░░░░

======================================================================

✓ Ciclo #1 completo!
Aguardando 2 segundos antes do próximo ciclo...
```

---

## 📁 Versões Disponíveis

### 1. `girassol.py` - Versão Completa (Recomendado)
**Características:**
- ✅ Varredura completa com análise de dados
- ✅ Estatísticas detalhadas (min/max/média/contraste)
- ✅ Detecção de regiões de alta luz
- ✅ Interface visual rica (barras, bordas)
- ✅ Média de múltiplas leituras (reduz ruído)
- ✅ Movimento suave ao retornar à posição
- ✅ Monitoramento durante rastreamento

**Tamanho:** ~250 linhas (bem comentado)

**Quando usar:**
- Demonstração profissional
- Apresentação do projeto
- Análise detalhada de comportamento

---

### 2. `girassol_simples.py` - Versão Simplificada
**Características:**
- ✅ Algoritmo básico de busca
- ✅ Output minimalista
- ✅ Fácil de entender
- ✅ Código compacto

**Tamanho:** ~70 linhas

**Quando usar:**
- Primeiro teste do conceito
- Entender o algoritmo básico
- Hardware limitado

---

## 🚀 Como Usar

### 1. Preparação:
```bash
# Conecte o hardware:
- LDR em GPIO28 (terminal jacaré "ADC")
- Servo em GPIO2 (conector J5, SDA)
```

### 2. Escolha a versão:
```bash
# Versão completa (recomendado):
- Abra girassol.py no Thonny

# Versão simples:
- Abra girassol_simples.py no Thonny
```

### 3. Execute:
```bash
- Pressione F5 no Thonny
- Pressione ENTER quando solicitado
- Observe a varredura e rastreamento
```

### 4. Teste:
```bash
- Use lanterna do celular como "sol"
- Mova a lanterna para diferentes posições
- Veja o servo "procurar" e "apontar" para a luz
```

---

## 🎬 Demonstração Sugerida

### Setup para Apresentação:

1. **Monte um "sol artificial":**
   - Lanterna LED fixa em tripé
   - Ou celular com lanterna
   - A ~30-50cm do LDR

2. **Posicione o servo:**
   - Cole uma seta/ponteiro no eixo do servo
   - Desenhe uma escala de 0-180° no fundo

3. **Demonstração:**
   ```
   Ciclo 1: Lanterna à esquerda (30°)
      → Servo varre e aponta para ~30°

   Ciclo 2: Mova lanterna para direita (150°)
      → Servo varre e aponta para ~150°

   Ciclo 3: Apague a lanterna
      → Servo busca mas não encontra luz forte
      → Fica em posição neutra ou última conhecida
   ```

---

## 🔧 Troubleshooting

### Servo não encontra a luz:
**Problema:** Sempre vai para o mesmo ângulo
**Soluções:**
- Aumente o contraste (ilumine mais ou escureça ambiente)
- Reduza `SCAN_STEP` para varredura mais precisa
- Aumente `SAMPLES_PER_ANGLE` para reduzir ruído

### Varredura muito lenta:
**Problema:** Demora muito para completar ciclo
**Soluções:**
- Aumente `SCAN_STEP` (ex: 10° em vez de 5°)
- Reduza `SCAN_DELAY_MS` (ex: 50ms em vez de 100ms)
- Reduza `SAMPLES_PER_ANGLE` (ex: 1 em vez de 3)

### Servo oscila/não estabiliza:
**Problema:** Fica mudando de posição rapidamente
**Soluções:**
- Aumente `TRACK_TIME_SEC` (ex: 10s em vez de 5s)
- Implemente histerese (só muda se diferença > X graus)
- Aumente `SAMPLES_PER_ANGLE` para leituras mais estáveis

---

## 📚 Aplicações Práticas

### 1. Rastreador Solar para Painéis Fotovoltaicos
- Aumenta eficiência em 30-40%
- Segue o sol ao longo do dia
- Reduz necessidade de muitos painéis

### 2. Sistema de Iluminação Natural Inteligente
- Persianas que seguem luz do sol
- Redirecionadores de luz natural
- Economia de energia elétrica

### 3. Estação Meteorológica
- Sensor de direção predominante da luz
- Detecção de nuvens (queda abrupta de luz)
- Análise de condições climáticas

### 4. Robótica Educacional
- Demonstração de algoritmos de busca
- Introdução a sistemas de controle
- Conceitos de otimização

---

## 📈 Melhorias Futuras

### v2 - Rastreamento Contínuo:
```python
# Em vez de parar por X segundos, monitora luz continuamente
# Se detectar mudança > threshold, faz nova varredura
```

### v3 - Histórico e Predição:
```python
# Armazena histórico de posições
# Prediz onde a luz estará no próximo ciclo
# Reduz tempo de busca
```

### v4 - Display OLED:
```python
# Mostra gráfico da varredura no display interno
# Exibe ângulo atual e intensidade de luz
# Interface visual rica
```

### v5 - Duplo Eixo (Pan-Tilt):
```python
# Adiciona segundo servo (eixo vertical)
# Rastreamento 3D da fonte de luz
# Busca em toda a esfera ao redor
```

---

## 🎓 Conceitos Abordados

Este projeto demonstra:

- ✅ **Algoritmos de busca/otimização** (encontrar máximo)
- ✅ **Processamento de sinais** (média, filtros)
- ✅ **Máquinas de estado** (Varredura → Análise → Rastreamento)
- ✅ **Controle de atuadores** (PWM, movimento suave)
- ✅ **Aquisição de dados** (ADC, múltiplas amostras)
- ✅ **Interface rica** (barras visuais, formatação)
- ✅ **Estruturação de código** (funções bem definidas)

---

## 📝 Para o Relatório Técnico

**Elementos para destacar:**

1. **Algoritmo de Busca:**
   - Explique o processo de varredura
   - Mostre o pseudocódigo
   - Compare com medidor simples

2. **Otimização:**
   - Média de amostras (reduz ruído)
   - Detecção de regiões (não apenas ponto único)
   - Trade-off velocidade vs precisão

3. **Aplicação Prática:**
   - Rastreadores solares reais
   - Eficiência energética
   - Impacto econômico

4. **Dados Experimentais:**
   - Capture screenshots do output
   - Faça gráficos de luz vs ângulo
   - Mostre análise de contraste

---

**Bom projeto! 🌻🚀**

Qualquer dúvida, consulte os comentários no código ou rode a versão simplificada primeiro!
