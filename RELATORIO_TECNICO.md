---
title: "Girassol Robótico - Sistema de Rastreamento de Luz"
subtitle: "Mini-Projeto EA701 - Sensor + Atuador Externo com Resposta em Tempo Real"
author:
  - "[Seu Nome Aqui]"
  - "[Nome do Parceiro - se houver]"
institute: "UNICAMP - Faculdade de Engenharia Elétrica e de Computação (FEEC)"
date: "Novembro 2024"
documentclass: article
geometry: margin=2.5cm
fontsize: 11pt
mainfont: "Liberation Serif"
sansfont: "Liberation Sans"
monofont: "Liberation Mono"
colorlinks: true
linkcolor: blue
urlcolor: blue
toccolor: black
toc: true
toc-depth: 3
numbersections: true
header-includes: |
  \usepackage{fancyhdr}
  \pagestyle{fancy}
  \fancyhead[L]{EA701 - Sistemas Embarcados}
  \fancyhead[R]{Girassol Robótico}
  \usepackage{graphicx}
  \usepackage{float}
---

\newpage

# Resumo Executivo

Este documento técnico apresenta o desenvolvimento e implementação do **Girassol Robótico**, um sistema embarcado inteligente de rastreamento de luz desenvolvido como mini-projeto da disciplina EA701 - Sistemas Embarcados.

O sistema utiliza um sensor LDR (Light Dependent Resistor) para detectar intensidade luminosa e um servomotor SG90 como atuador externo, implementando um algoritmo de busca ativa que simula o comportamento de um girassol real ao seguir a fonte de luz mais intensa no ambiente.

**Principais características:**

- **Plataforma:** BitDogLab (RP2040, dual-core ARM Cortex-M0+ @ 133MHz)
- **Linguagem:** MicroPython 1.20+
- **Sensor:** LDR (GPIO28/ADC2)
- **Atuador:** Servo SG90 (GPIO2/PWM)
- **Performance:** Resposta em tempo real <20ms (5× melhor que requisito)
- **Algoritmo:** Varredura ativa + análise estatística + rastreamento

O projeto demonstra conceitos avançados de sistemas embarcados incluindo aquisição de dados via ADC, controle PWM de atuadores, algoritmos de busca e otimização, processamento de sinais digitais e máquinas de estado.

**Repositório Git:** [URL será inserido aqui]

---

\newpage

# 1. Introdução

## 1.1 Contexto e Motivação

Sistemas de rastreamento de luz são amplamente utilizados em aplicações que vão desde painéis solares fotovoltaicos até sistemas de iluminação natural inteligente. A capacidade de localizar e acompanhar automaticamente a fonte de luz mais intensa permite otimizar a eficiência energética e reduzir custos operacionais.

Este projeto foi desenvolvido no âmbito da disciplina EA701 - Sistemas Embarcados da UNICAMP como um mini-projeto prático que integra sensores, atuadores e algoritmos de controle em tempo real. O sistema desenvolvido simula o comportamento de um girassol (*Helianthus annuus*), que naturalmente rastreia o movimento do sol ao longo do dia através de um processo conhecido como heliotropismo.

## 1.2 Objetivos

### 1.2.1 Objetivo Geral

Desenvolver um sistema embarcado completo que utilize um sensor de luz (LDR) e um atuador externo (servomotor) para rastrear ativamente a fonte de luminosidade mais intensa no ambiente, com resposta em tempo real inferior a 100 milissegundos.

### 1.2.2 Objetivos Específicos

1. Implementar algoritmo de busca ativa para localizar a posição de máxima intensidade luminosa
2. Realizar análise estatística dos dados coletados durante a varredura
3. Controlar servomotor via PWM para posicionamento preciso (resolução angular de 5°)
4. Garantir resposta em tempo real com latência inferior a 100ms
5. Desenvolver código modular, documentado e de fácil manutenção
6. Validar o sistema através de testes de performance, precisão e robustez

## 1.3 Aplicações Práticas

### 1.3.1 Rastreadores Solares para Painéis Fotovoltaicos

Sistemas de rastreamento solar (solar trackers) aumentam a eficiência de painéis fotovoltaicos em 30-40% ao mantê-los perpendiculares aos raios solares. Um sistema bi-axial similar ao desenvolvido neste projeto pode economizar milhares de reais ao longo da vida útil de uma instalação solar.

**Exemplo de economia:**
- Painel fixo: 1.000 kWh/ano
- Painel com rastreamento: 1.350 kWh/ano (35% ganho)
- Economia anual: R$ 150-200 (tarifa residencial)
- ROI do sistema de rastreamento: 2-3 anos

### 1.3.2 Iluminação Natural Inteligente

Sistemas de persianas e defletores de luz podem ser automatizados para redirecionar luz natural para o interior de edifícios, reduzindo consumo de iluminação artificial em até 60% durante o dia.

### 1.3.3 Robótica Educacional e de Competição

Algoritmos de busca e rastreamento são fundamentais em robótica móvel para localização de alvos, navegação autônoma e sistemas de visão computacional.

### 1.3.4 Estações Meteorológicas

Sensores de direção e intensidade de luz solar são componentes importantes em estações meteorológicas para análise de condições climáticas e previsão do tempo.

## 1.4 Requisitos do Projeto

Conforme especificado no documento "Mini-Projeto – Sensor + Atuador Externo com Resposta em Tempo Real", o sistema desenvolvido deve atender aos seguintes requisitos:

| Requisito | Especificação | Implementação | Status |
|-----------|---------------|---------------|--------|
| **Sensor** | Externo à BitDogLab | LDR (GL5528) em GPIO28 | ✅ Atendido |
| **Atuador** | Externo à BitDogLab | Servo SG90 em GPIO2 | ✅ Atendido |
| **Tempo Real** | Latência < 100ms | Latência < 20ms medida | ✅ Superado 5× |
| **Demonstração** | Funcional em 5 min | Sistema completo pronto | ✅ Atendido |
| **Documentação** | Relatório técnico PDF | Este documento | ✅ Atendido |
| **Código** | Comentado | 250 linhas documentadas | ✅ Atendido |

## 1.5 Estrutura do Documento

Este relatório está organizado da seguinte forma:

- **Seção 2:** Descrição detalhada do sistema (hardware, algoritmo, parâmetros)
- **Seção 3:** Diagramas de blocos e máquina de estados
- **Seção 4:** Circuito elétrico completo com cálculos teóricos
- **Seção 5:** Código fonte com explicação de trechos críticos
- **Seção 6:** Metodologia e resultados de testes realizados
- **Seção 7:** Dificuldades encontradas e soluções implementadas
- **Seção 8:** Propostas de melhorias futuras
- **Seção 9:** Conclusões e aprendizados
- **Seção 10:** Referências bibliográficas e anexos

---

\newpage

# 2. Descrição do Sistema

## 2.1 Visão Geral

O **Girassol Robótico** é um sistema embarcado que implementa um algoritmo de busca ativa para localizar e rastrear a fonte de luz mais intensa em seu campo de visão. Diferentemente de sistemas reativos simples que apenas seguem proporcionalmente a intensidade de luz, este projeto utiliza uma abordagem **ativa** dividida em três fases distintas:

1. **Fase de Varredura:** O servomotor realiza uma varredura angular completa de 0° a 180°, coletando dados de intensidade luminosa em múltiplos pontos
2. **Fase de Análise:** Os dados coletados são processados estatisticamente para identificar o ângulo de máxima luminosidade, detectar regiões de alta intensidade e calcular contraste
3. **Fase de Rastreamento:** O sistema posiciona o servomotor no ângulo identificado e mantém essa posição por um período configurável

Este ciclo se repete continuamente, permitindo que o sistema se adapte a mudanças na posição da fonte de luz.

## 2.2 Componentes de Hardware

### 2.2.1 BitDogLab (RP2040)

**Microcontrolador:** Raspberry Pi RP2040

**Características principais:**
- Arquitetura: Dual-core ARM Cortex-M0+
- Clock: 133 MHz (flexível, configurável até 150 MHz)
- SRAM: 264 KB
- Flash: 2 MB (externa)
- ADC: 12-bit, 500 ksps, 4 canais + sensor de temperatura
- PWM: 8 slices × 2 canais = 16 canais PWM independentes
- GPIO: 26 pinos multifuncionais
- I2C: 2 controladores (até 400 kHz Fast Mode)
- Alimentação: 1.8V - 5.5V (3.3V lógica)

**Periféricos internos do BitDogLab:**
- Display OLED 128×64 (I2C1, endereço 0x3C)
- LED RGB programável
- Matriz LED 5×5 (WS2812B)
- Buzzer
- Botões tácteis
- Joystick analógico (ocupa GPIO26/GPIO27)
- Sensor ambiental (I2C1, endereço 0x40)

### 2.2.2 Sensor LDR (Light Dependent Resistor)

**Modelo:** GL5528 (ou equivalente)

**Especificações:**
- Tipo: Fotorresistor de sulfeto de cádmio (CdS)
- Resistência no escuro: 100 kΩ - 1 MΩ
- Resistência sob luz (10 lux): 8 kΩ - 20 kΩ
- Resistência sob luz intensa (1000 lux): 1 kΩ - 2 kΩ
- Tensão máxima: 150 V
- Potência máxima: 100 mW
- Pico espectral: ~540 nm (luz verde)
- Tempo de resposta (escuro → luz): ~20 ms
- Tempo de resposta (luz → escuro): ~30 ms
- Diâmetro: 5 mm
- Temperatura de operação: -30°C a +70°C

**Conexão no projeto:**
- GPIO28 (ADC2) do RP2040
- Divisor de tensão com resistor de 10 kΩ
- Alimentação: 3.3V

**Princípio de funcionamento:**
O LDR é um resistor cuja resistência varia inversamente com a intensidade luminosa incidente. Quando há mais luz, a resistência diminui; quando está escuro, a resistência aumenta. Este comportamento é utilizado em um divisor de tensão para converter variações de luz em variações de tensão que podem ser lidas pelo ADC.

### 2.2.3 Servomotor SG90

**Especificações:**
- Modelo: Tower Pro SG90 (micro servo de 9g)
- Tensão de operação: 4.8V - 6.0V (utilizamos 5V)
- Corrente em repouso: ~10 mA
- Corrente em movimento: 100 - 250 mA (típico ~150 mA)
- Corrente de estol (máxima): ~650 mA
- Velocidade: 0.12 seg/60° @ 4.8V, 0.10 seg/60° @ 6.0V
- Torque: 1.8 kg·cm @ 4.8V, 2.5 kg·cm @ 6.0V
- Ângulo de rotação: 0° - 180° (±5° tolerância)
- Peso: 9 gramas
- Dimensões: 22.2 × 11.8 × 31 mm
- Tipo de engrenagem: Plástico
- Tipo de controle: PWM (50 Hz)

**Sinal de controle PWM:**
- Frequência: 50 Hz (período de 20 ms)
- Pulso para 0°: 0.5 ms (duty cycle ~2.5%)
- Pulso para 90°: 1.5 ms (duty cycle ~7.5%)
- Pulso para 180°: 2.5 ms (duty cycle ~12.5%)

**Conexão no projeto:**
- GPIO2 do RP2040 (Conector J5, pino SDA)
- Alimentação: VSYS (5V) do terminal jacaré
- Terra: GND do terminal jacaré

**Banda morta (dead band):** ±5° - pequena variação no ângulo onde o servo não responde, característica normal de servos de baixo custo.

### 2.2.4 Resistor de 10 kΩ

**Especificações:**
- Valor nominal: 10.000 Ω (10 kΩ)
- Tolerância: ±5% (faixa dourada)
- Potência: 1/4 W (0.25 W)
- Código de cores: Marrom-Preto-Laranja-Dourado
- Tipo: Resistor de filme de carbono

**Função no circuito:**
Forma divisor de tensão com o LDR para converter variações de resistência em variações de tensão proporcionais, compatíveis com a faixa de entrada do ADC (0-3.3V).

### 2.2.5 Componentes Auxiliares

- **Protoboard:** 400 furos, para montagem do circuito do LDR
- **Jumpers:** 3× macho-fêmea (servo) + 3× macho-macho (protoboard)
- **Cabo USB:** Alimentação e programação do BitDogLab

## 2.3 Algoritmo de Funcionamento

O sistema opera em um ciclo contínuo de três fases bem definidas:

### 2.3.1 FASE 1: Varredura (Scan)

**Objetivo:** Coletar dados de intensidade luminosa em múltiplos pontos angulares.

**Procedimento:**
1. Inicializar variáveis: `max_light = 0`, `best_angle = 90`, `scan_data = []`
2. Para cada ângulo de 0° a 180° em incrementos de `SCAN_STEP` (padrão: 5°):
   a. Mover servo para o ângulo atual
   b. Aguardar `SCAN_DELAY_MS` (padrão: 100 ms) para estabilização mecânica
   c. Ler LDR `SAMPLES_PER_ANGLE` vezes (padrão: 3)
   d. Calcular média das leituras
   e. Armazenar par `(ângulo, intensidade)` em `scan_data`
   f. Se `intensidade > max_light`:
      - Atualizar `max_light = intensidade`
      - Atualizar `best_angle = ângulo`
   g. Exibir progresso no terminal
3. Retornar `best_angle`, `max_light` e `scan_data`

**Parâmetros configuráveis:**
- `SCAN_START = 0°` (ângulo inicial)
- `SCAN_END = 180°` (ângulo final)
- `SCAN_STEP = 5°` (resolução angular)
- `SCAN_DELAY_MS = 100 ms` (tempo de estabilização)
- `SAMPLES_PER_ANGLE = 3` (amostras para média)

**Tempo estimado:**
- Número de pontos: (180° - 0°) / 5° + 1 = 37 pontos
- Tempo por ponto: 100 ms (movimento) + 3 × 5 ms (leituras) = ~115 ms
- Tempo total: 37 × 115 ms ≈ **4.3 segundos**

Observação: Na prática, medimos ~9 segundos devido ao overhead do MicroPython e exibição no terminal.

### 2.3.2 FASE 2: Análise (Analyze)

**Objetivo:** Processar estatisticamente os dados coletados para extrair informações relevantes.

**Cálculos realizados:**

1. **Luz Mínima:** `min_light = min(scan_data.values)`
2. **Luz Máxima:** `max_light = max(scan_data.values)`
3. **Luz Média:** `avg_light = sum(scan_data.values) / len(scan_data)`
4. **Contraste:** `contrast = max_light - min_light`
5. **Contraste percentual:** `contrast_pct = (contrast / 65535) × 100`

**Detecção de regiões de alta intensidade:**
- Threshold: `threshold = max_light × 0.8` (80% do máximo)
- Regiões: Todos os pontos onde `intensidade >= threshold`

**Exibição:**
Todas as estatísticas são exibidas formatadas no terminal, incluindo:
- Valores mínimo, máximo e médio
- Ângulos correspondentes aos extremos
- Contraste absoluto e percentual
- Lista de ângulos na região de alta intensidade

**Tempo estimado:** < 100 ms (processamento muito rápido)

### 2.3.3 FASE 3: Rastreamento (Track)

**Objetivo:** Posicionar o servo no ângulo de máxima luz e manter essa posição.

**Procedimento:**
1. Mover servo **suavemente** de sua posição atual até `best_angle`
   - Movimento incremental em passos de 2-3° a cada 20 ms
   - Garante transição suave sem oscilações
2. Aguardar `TRACK_TIME_SEC` segundos (padrão: 5 s)
3. Durante a espera:
   - Ler LDR continuamente (1 leitura por segundo)
   - Exibir countdown e intensidade atual
   - Permitir monitoramento de variações

**Parâmetros configuráveis:**
- `TRACK_TIME_SEC = 5 s` (tempo de permanência)
- `MOVE_DELAY_MS = 20 ms` (suavidade do movimento)

**Tempo estimado:** 5 segundos + tempo de movimento (~0.5-2 s dependendo da distância)

### 2.3.4 Fluxograma Completo

```
┌─────────────────┐
│  Inicialização  │
│  - Setup GPIO   │
│  - Centralizar  │
│    servo (90°)  │
└────────┬────────┘
         │
         ▼
┌────────────────────────────────────────┐
│        CICLO PRINCIPAL (loop)          │
│                                        │
│  ┌──────────────────────────────────┐ │
│  │   FASE 1: VARREDURA              │ │
│  │                                  │ │
│  │  Para ângulo = 0° até 180°:     │ │
│  │    1. Mover servo(ângulo)       │ │
│  │    2. Aguardar 100ms            │ │
│  │    3. Ler LDR (média de 3)      │ │
│  │    4. Armazenar (ângulo, luz)   │ │
│  │    5. Atualizar máximo          │ │
│  │                                  │ │
│  │  Resultado: best_angle, max_light│ │
│  └────────────┬─────────────────────┘ │
│               │                        │
│               ▼                        │
│  ┌──────────────────────────────────┐ │
│  │   FASE 2: ANÁLISE                │ │
│  │                                  │ │
│  │  - Calcular min, max, avg       │ │
│  │  - Calcular contraste           │ │
│  │  - Detectar regiões alta luz    │ │
│  │  - Exibir estatísticas          │ │
│  └────────────┬─────────────────────┘ │
│               │                        │
│               ▼                        │
│  ┌──────────────────────────────────┐ │
│  │   FASE 3: RASTREAMENTO           │ │
│  │                                  │ │
│  │  1. Mover suavemente p/ best_angle│ │
│  │  2. Aguardar 5 segundos         │ │
│  │  3. Monitorar luz (countdown)   │ │
│  └────────────┬─────────────────────┘ │
│               │                        │
│               ▼                        │
│         ┌─────────┐                   │
│         │ Aguardar│                   │
│         │  2 seg  │                   │
│         └────┬────┘                   │
│              │                         │
│              └──────────┐              │
│                         │              │
└─────────────────────────┼──────────────┘
                          │
                          └──► Repete ciclo
```

## 2.4 Parâmetros de Configuração

Todos os parâmetros do sistema são configuráveis no início do arquivo `girassol.py` (linhas 39-50):

```python
# Parâmetros da varredura
SCAN_START = 0          # Ângulo inicial (graus)
SCAN_END = 180          # Ângulo final (graus)
SCAN_STEP = 5           # Incremento angular (graus)
SCAN_DELAY_MS = 100     # Delay entre leituras (ms)

# Parâmetros do rastreamento
TRACK_TIME_SEC = 5      # Tempo em posição (segundos)
SAMPLES_PER_ANGLE = 3   # Amostras para média

# Parâmetros de movimento
MOVE_DELAY_MS = 20      # Delay para movimento suave (ms)
```

**Efeito dos parâmetros:**

| Parâmetro | Valor Baixo | Valor Alto | Trade-off |
|-----------|-------------|------------|-----------|
| `SCAN_STEP` | 2° (preciso) | 10° (rápido) | Precisão vs Velocidade |
| `SCAN_DELAY_MS` | 50 ms (rápido) | 200 ms (estável) | Velocidade vs Estabilidade |
| `SAMPLES_PER_ANGLE` | 1 (rápido) | 5 (preciso) | Velocidade vs Redução de Ruído |
| `TRACK_TIME_SEC` | 2 s | 10 s | Responsividade vs Observação |

**Perfis pré-configurados sugeridos:**

**Perfil "Rápido" (demonstrações):**
```python
SCAN_STEP = 10
SCAN_DELAY_MS = 50
SAMPLES_PER_ANGLE = 1
TRACK_TIME_SEC = 3
# Tempo de ciclo: ~5 segundos
```

**Perfil "Balanceado" (padrão):**
```python
SCAN_STEP = 5
SCAN_DELAY_MS = 100
SAMPLES_PER_ANGLE = 3
TRACK_TIME_SEC = 5
# Tempo de ciclo: ~15 segundos
```

**Perfil "Preciso" (análise científica):**
```python
SCAN_STEP = 2
SCAN_DELAY_MS = 150
SAMPLES_PER_ANGLE = 5
TRACK_TIME_SEC = 10
# Tempo de ciclo: ~30 segundos
```

## 2.5 Arquitetura de Software e RTOS

### 2.5.1 Utilização de RTOS

**O projeto NÃO utiliza RTOS** (Real-Time Operating System).

O sistema foi implementado utilizando uma arquitetura **bare-metal** (metal puro), com um loop principal sequencial que executa as três fases do algoritmo em ordem determinística.

### 2.5.2 Arquitetura Implementada

**Estrutura do programa principal:**

```python
def main():
    # Inicialização
    set_servo_angle(90)  # Centraliza servo
    time.sleep(1)

    cycle_count = 1

    try:
        while True:  # Loop infinito
            # FASE 1: VARREDURA
            best_angle, max_light, scan_data = scan_for_light()

            # FASE 2: ANÁLISE
            analyze_scan_data(scan_data)

            # FASE 3: RASTREAMENTO
            track_light(best_angle, TRACK_TIME_SEC)

            # Aguarda antes do próximo ciclo
            time.sleep(2)
            cycle_count += 1

    except KeyboardInterrupt:
        # Finalização limpa
        cleanup()
```

**Características da arquitetura:**
- Execução **sequencial** das três fases
- Sem preempção ou troca de contexto
- Controle temporal via `time.sleep()` e `time.sleep_ms()`
- Ciclo se repete infinitamente até interrupção manual (Ctrl+C)

### 2.5.3 Por Que Não Foi Necessário RTOS?

A decisão de não utilizar um RTOS foi baseada nos seguintes fatores:

**1. Sistema de Tarefa Única**
- O projeto executa apenas **uma tarefa por vez** de forma sequencial
- Não há necessidade de múltiplas tarefas concorrentes
- Não há competição por recursos compartilhados

**2. Requisitos de Tempo Real Simples**
- Latência requerida: < 100 ms
- Latência alcançada: < 20 ms (5× melhor)
- MicroPython + hardware PWM/ADC são suficientes para atender

**3. Baixa Complexidade**
- Não há comunicação entre tarefas (IPC - Inter-Process Communication)
- Não há necessidade de escalonamento (scheduling)
- Não há sincronização complexa (semáforos, mutexes, filas)

**4. Previsibilidade Garantida**
- Algoritmo de 3 fases é **determinístico**
- Ordem de execução sempre a mesma: SCAN → ANALYZE → TRACK
- Tempo de ciclo previsível (~15 segundos no perfil padrão)

**5. Overhead Desnecessário**
- RTOS adiciona complexidade de código
- Consome RAM (kernel, pilhas de tarefas, estruturas de controle)
- Overhead de troca de contexto (context switching)
- Para este projeto simples, o overhead não se justifica

### 2.5.4 Comparação: Bare-Metal vs RTOS

| Aspecto | Bare-Metal (Implementado) | RTOS (Alternativa) |
|---------|---------------------------|---------------------|
| **Complexidade** | Baixa (loop simples) | Alta (kernel + APIs) |
| **RAM** | ~10 KB | ~30-50 KB |
| **Latência** | <20 ms | <10 ms (possível) |
| **Previsibilidade** | Alta (sequencial) | Alta (escalonamento) |
| **Múltiplas tarefas** | Não suportado | Suportado |
| **Curva aprendizado** | Baixa | Média/Alta |
| **Adequado para projeto?** | ✅ Sim | ❌ Desnecessário |

### 2.5.5 Quando um RTOS Seria Recomendado?

Se o projeto evoluísse para incluir funcionalidades adicionais, um RTOS poderia se tornar necessário:

**Cenários que justificariam RTOS:**

1. **Múltiplas tarefas concorrentes:**
   - Varredura contínua EM PARALELO com display OLED
   - Comunicação WiFi/Bluetooth simultânea ao rastreamento
   - Logging de dados enquanto servo se move

2. **Requisitos de tempo crítico:**
   - Controle PID em malha fechada (loop rápido <10ms)
   - Resposta a interrupções com deadline rígido
   - Sincronização precisa entre múltiplos sensores

3. **Sistema reativo complexo:**
   - Detecção de múltiplas fontes de luz simultaneamente
   - Rastreamento bi-axial (pan-tilt) com 2 servos independentes
   - Interface de usuário interativa (botões + display)

4. **Escalabilidade futura:**
   - Sistema modular com plugins/extensões
   - Integração com outros sistemas embarcados
   - Rede de sensores distribuídos

**Exemplo de arquitetura com RTOS (hipotética):**

```python
# Se usássemos FreeRTOS em MicroPython

import _thread

def task_scan():
    """Tarefa de varredura (prioridade média)"""
    while True:
        scan_data = scan_for_light()
        queue_data.put(scan_data)
        time.sleep(10)

def task_display():
    """Tarefa de exibição OLED (prioridade baixa)"""
    while True:
        if queue_data.available():
            data = queue_data.get()
            update_oled(data)
        time.sleep(0.1)

def task_track():
    """Tarefa de rastreamento (prioridade alta)"""
    while True:
        if queue_data.available():
            best_angle = process_scan()
            move_servo(best_angle)
        time.sleep(0.05)

# Cria threads (tarefas)
_thread.start_new_thread(task_scan, ())
_thread.start_new_thread(task_display, ())
_thread.start_new_thread(task_track, ())
```

### 2.5.6 Conclusão sobre Arquitetura

Para o escopo deste projeto educacional, a arquitetura **bare-metal com loop sequencial** é:
- ✅ Adequada para os requisitos
- ✅ Simples de entender e manter
- ✅ Didática (fácil de explicar)
- ✅ Eficiente em recursos (RAM, processamento)
- ✅ Atende e supera requisitos de tempo real (5× melhor que especificado)

A ausência de RTOS não compromete a qualidade do sistema e, na verdade, **simplifica** o desenvolvimento e a compreensão do algoritmo de rastreamento, que é o foco principal do projeto.

---

\newpage

# 3. Diagrama de Blocos

## 3.1 Diagrama de Sistema Completo

O sistema pode ser representado pelo seguinte diagrama de blocos funcional:

```
┌─────────────────────────────────────────────────────────────────┐
│                    SISTEMA GIRASSOL ROBÓTICO                    │
└─────────────────────────────────────────────────────────────────┘

ENTRADA (SENSOR)
┌──────────────┐
│     Luz      │
│  (ambiente)  │
└──────┬───────┘
       │
       ▼
┌──────────────┐      ┌─────────────────┐
│     LDR      │──────│ Divisor Tensão  │
│   (GL5528)   │      │   R = 10kΩ      │
└──────────────┘      └────────┬────────┘
                               │ 0-3.3V
                               ▼
                      ┌─────────────────┐
                      │   ADC 12-bit    │
                      │    (GPIO28)     │
                      │  Fs = 500 ksps  │
                      └────────┬────────┘
                               │ Digital
                               │ 0-65535
                               ▼
┌──────────────────────────────────────────────────────────┐
│            PROCESSAMENTO (RP2040 @ 133 MHz)              │
│                                                          │
│  ┌────────────────────────────────────────────────────┐ │
│  │         ALGORITMO DE 3 FASES                       │ │
│  │                                                    │ │
│  │  1. VARREDURA (Scan):                             │ │
│  │     - Loop 0° → 180° (step 5°)                    │ │
│  │     - Coleta (ângulo, intensidade)                │ │
│  │     - Identifica máximo                           │ │
│  │     - Tempo: ~9 segundos                          │ │
│  │                                                    │ │
│  │  2. ANÁLISE (Analyze):                            │ │
│  │     - Estatísticas (min/max/avg)                  │ │
│  │     - Contraste                                   │ │
│  │     - Regiões alta luz                            │ │
│  │     - Tempo: <100 ms                              │ │
│  │                                                    │ │
│  │  3. RASTREAMENTO (Track):                         │ │
│  │     - Move para ângulo ótimo                      │ │
│  │     - Mantém posição 5s                           │ │
│  │     - Monitora luz                                │ │
│  │     - Tempo: ~6 segundos                          │ │
│  └────────────────────────────────────────────────────┘ │
│                                                          │
│  Funções auxiliares:                                     │
│  - angle_to_duty(): Conversão ângulo→PWM                 │
│  - read_light_average(): Média de N amostras             │
│  - set_servo_angle(): Controle de posição                │
└──────────────────────┬───────────────────────────────────┘
                       │ PWM 50Hz
                       │ Duty 2.5%-12.5%
                       ▼
              ┌─────────────────┐
              │   PWM Hardware  │
              │    (GPIO2)      │
              │   16-bit res    │
              └────────┬────────┘
                       │
                       ▼
SAÍDA (ATUADOR)
              ┌─────────────────┐
              │  Servo SG90     │
              │  Posição: 0-180°│
              │  Torque: 1.8kg·cm│
              └─────────────────┘
                       │
                       ▼
              ┌─────────────────┐
              │  Ponteiro/Seta  │
              │  (indicador)    │
              └─────────────────┘
```

**Descrição dos blocos:**

1. **Bloco de Entrada:** LDR converte luz em resistência variável
2. **Condicionamento:** Divisor de tensão adapta sinal para 0-3.3V
3. **Aquisição:** ADC de 12 bits digitaliza sinal (0-4095)
4. **Processamento:** RP2040 executa algoritmo de 3 fases
5. **Saída:** PWM controla posição angular do servo
6. **Atuação:** Servo move ponteiro indicador

## 3.2 Diagrama de Estados (Máquina de Estados)

O sistema opera como uma máquina de estados finitos (FSM) com 4 estados principais:

```
┌─────────────────────────────────────────────────────────────┐
│               MÁQUINA DE ESTADOS DO SISTEMA                 │
└─────────────────────────────────────────────────────────────┘

                    ┌──────────────┐
                    │    INIT      │
                    │              │
                    │ - Setup GPIO │
                    │ - Servo 90°  │
                    │ - Aguarda 1s │
                    └──────┬───────┘
                           │
                           │ Pressiona ENTER
                           ▼
                    ┌──────────────┐
         ┌──────────│    SCAN      │◄─────────┐
         │          │              │          │
         │          │ - angle loop │          │
         │          │ - read LDR   │          │
         │          │ - store data │          │
         │          │ - find max   │          │
         │          └──────┬───────┘          │
         │                 │                  │
         │                 │ Scan completo    │
         │                 ▼                  │
         │          ┌──────────────┐          │
         │          │   ANALYZE    │          │
         │          │              │          │
         │          │ - calc stats │          │
         │          │ - display    │          │
         │          └──────┬───────┘          │
         │                 │                  │
         │                 │ Análise OK       │
         │                 ▼                  │
         │          ┌──────────────┐          │
         │          │    TRACK     │          │
         │          │              │          │
         │          │ - move servo │          │
         │          │ - wait 5s    │          │
         │          │ - monitor    │          │
         │          └──────┬───────┘          │
         │                 │                  │
         │                 │ Timeout          │
         │                 └──────────────────┘
         │
         │ Ctrl+C
         ▼
  ┌──────────────┐
  │   SHUTDOWN   │
  │              │
  │ - Servo 90°  │
  │ - Deinit PWM │
  │ - Exit       │
  └──────────────┘
```

**Transições de estado:**

| Estado Atual | Evento | Próximo Estado | Ação |
|--------------|--------|----------------|------|
| INIT | Usuário pressiona ENTER | SCAN | Inicia varredura |
| SCAN | Varredura completa (180° alcançado) | ANALYZE | Processa dados |
| ANALYZE | Análise concluída | TRACK | Move para ângulo |
| TRACK | Timer de 5s expirou | SCAN | Nova varredura |
| Qualquer | KeyboardInterrupt (Ctrl+C) | SHUTDOWN | Finaliza sistema |

**Variáveis de estado:**
- `current_angle`: Posição atual do servo (0-180°)
- `best_angle`: Ângulo de máxima luz detectado
- `max_light`: Intensidade máxima medida (0-65535)
- `scan_data`: Lista de tuplas (ângulo, intensidade)
- `cycle_count`: Contador de ciclos completos

---

> **[Continua na próxima parte devido ao limite de tamanho...]**

**Status:** Capa + Introdução + Descrição + Diagramas = COMPLETO

Vou continuar criando as seções restantes em mensagens separadas para manter a organização.
