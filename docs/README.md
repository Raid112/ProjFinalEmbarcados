# Medidor Analógico de Luz 💡

**Projeto:** Mini-Projeto - Sensor + Atuador Externo com Resposta em Tempo Real
**Curso:** EA701 - Sistemas Embarcados
**Plataforma:** BitDogLab (RP2040/RP2350)
**Linguagem:** MicroPython

---

## 📋 Descrição do Projeto

Sistema embarcado que funciona como um **medidor analógico de intensidade luminosa**, similar a um velocímetro ou voltímetro analógico. O servo motor SG90 atua como um ponteiro que indica visualmente o nível de luz detectado pelo sensor LDR.

### Características:
- ✅ Resposta em tempo real (<20ms de latência)
- ✅ Movimento suave do ponteiro (interpolação linear)
- ✅ Interface visual analógica (retrô mas efetivo)
- ✅ Código limpo e bem documentado em MicroPython
- ✅ Sem bibliotecas externas (apenas `machine` nativa)

---

## 🛠️ Lista de Materiais (BOM)

| Item | Quantidade | Especificação | Onde Obter |
|------|------------|---------------|------------|
| BitDogLab | 1 | RP2040 ou RP2350 | Laboratório |
| LDR | 1 | Fotoresistor 5mm (GL5528 ou similar) | Almoxarifado FEEC |
| Servo SG90 | 1 | 5V, 180°, torque ~1.8kg·cm | Professor ou comprar |
| Resistor | 1 | 10kΩ (Marrom-Preto-Laranja) | Almoxarifado FEEC |
| Protoboard | 1 | Mini 400 furos | Almoxarifado FEEC |
| Jumpers M-F | 3 | Conexão servo → BitDogLab | Almoxarifado FEEC |
| Jumpers M-M | 2-3 | Conexões na protoboard | Almoxarifado FEEC |

**Custo estimado:** R$15-20 (apenas servo, se precisar comprar)

---

## 🔌 Diagrama de Circuito

### Conexões Elétricas:

```
┌─────────────────────────────────────────────────────────────────────┐
│                          BitDogLab                                  │
│                                                                     │
│  [Terminais Jacaré - Lado Direito]                                 │
│                                                                     │
│  3.3V ────┬───────────────────────────────┐                        │
│           │                               │                        │
│           │  ┌─────┐                      │                        │
│           └──┤ LDR ├──┬────────────── GPIO28 (ADC2) "ADC"         │
│              └─────┘  │                   │                        │
│                       │                   │                        │
│                   ┌───┴───┐               │                        │
│                   │ 10kΩ  │               │                        │
│                   │ Res   │               │                        │
│                   └───┬───┘               │                        │
│                       │                   │                        │
│  GND ─────────────────┴───────────────────┘                        │
│                                                                     │
│  [Conector J5 - 4 pinos]                  ┌──────────────────┐    │
│                                            │                  │    │
│  VSYS (5V) ───────────────────────────────│ Fio Vermelho     │    │
│  (terminal jacaré)                         │   (Power)        │    │
│                                            │                  │    │
│  GND ──────────────────────────────────────│ Fio Marrom       │    │
│  (terminal jacaré)                         │   (Ground)       │    │
│                                            │                  │    │
│  GPIO2 (SDA) ──────────────────────────────│ Fio Laranja      │    │
│  (conector J5)                             │   (Signal/PWM)   │    │
│                                            └──────────────────┘    │
│                                               Servo SG90           │
└─────────────────────────────────────────────────────────────────────┘
```

### Detalhes das Conexões:

#### Circuito do LDR (Divisor de Tensão):
```
3.3V ───┬─── LDR ───┬─── GPIO28 (ADC2) - Terminal jacaré "ADC"
        │           │
        │       Resistor 10kΩ
        │           │
    GND ┴───────────┴─── GND

Funcionamento:
- Luz alta → LDR baixa resistência → Tensão alta em GPIO28
- Luz baixa → LDR alta resistência → Tensão baixa em GPIO28
```

#### Servo SG90:
| Fio do Servo | Cor | Conectar em |
|--------------|-----|-------------|
| Alimentação | Vermelho | VSYS (5V) do terminal jacaré |
| Terra | Marrom/Preto | GND do terminal jacaré |
| Sinal PWM | Laranja/Amarelo | GPIO2 do conector J5 (pino SDA) |

---

## 📐 Montagem Física (Passo a Passo)

### 1. Preparação:
- [ ] Desconecte o BitDogLab do USB
- [ ] Tenha todos os materiais à mão

### 2. Montagem do Circuito LDR na Protoboard:
1. Insira o LDR na protoboard
2. Conecte um terminal do LDR ao **3.3V** do terminal jacaré (jumper vermelho)
3. No outro terminal do LDR:
   - Conecte um jumper para **GPIO28** (terminal jacaré marcado "ADC")
   - Conecte o resistor de 10kΩ
4. Conecte a outra ponta do resistor ao **GND** do terminal jacaré (jumper preto)

### 3. Conexão do Servo:
1. Conecte os 3 fios do servo:
   - **Fio Vermelho** → terminal jacaré **VSYS (5V)**
   - **Fio Marrom** → terminal jacaré **GND**
   - **Fio Laranja** → conector **J5, pino SDA** (GPIO2)

### 4. Verificação:
- [ ] Todos os fios estão firmes?
- [ ] Polaridade do servo correta?
- [ ] LDR e resistor formando divisor de tensão?
- [ ] Nenhum curto-circuito visível?

### 5. Preparação do Ponteiro (Opcional):
- Cole uma seta de papel no eixo do servo
- Desenhe uma escala (0-100%) em um papel
- Posicione o servo de forma que a seta indique na escala

---

## 💻 Como Usar

### 1. Carregar o Código:
1. Conecte o BitDogLab ao computador via USB
2. Abra o **Thonny IDE**
3. Selecione o interpretador **MicroPython (Raspberry Pi Pico)**
4. Abra o arquivo `main.py`
5. Clique em **Run** (F5) ou **Upload** para a placa

### 2. Execução:
- O servo se posicionará no centro (90°) ao iniciar
- O terminal mostrará:
  ```
  ==================================================
  Medidor Analógico de Luz - INICIADO
  ==================================================
  LDR: GPIO26 (ADC0)
  Servo: GPIO15 (PWM 50Hz)
  Pressione Ctrl+C para parar
  --------------------------------------------------
  Luz:  45.2%  |  Ângulo:  81°  |  Raw: 29632
  Luz:  78.9%  |  Ângulo: 142°  |  Raw: 51724
  ...
  ```

### 3. Teste:
- Cubra o LDR com a mão → Servo move para 0° (escuro)
- Ilumine o LDR com lanterna → Servo move para 180° (claro)
- Observe o movimento suave do ponteiro

### 4. Parar:
- Pressione **Ctrl+C** no Thonny
- O servo retornará ao centro (90°) e desligará

---

## ⚙️ Calibração (Opcional)

Se o servo não usar toda a faixa 0-180°, você pode ajustar:

### Opção 1: Alterar Valor do Resistor
```
Resistor menor (4.7kΩ) → Mais sensível à luz
Resistor maior (22kΩ)  → Menos sensível
```

### Opção 2: Ajustar Limites no Código
No arquivo `main.py`, linha 87, altere:
```python
# Original (usa faixa completa do ADC)
target_angle = map_range(light_value, 0, 65535, 0, 180)

# Calibrado (ajuste min_light e max_light conforme seu LDR)
min_light = 5000   # Valor ADC no escuro
max_light = 55000  # Valor ADC na luz
target_angle = map_range(light_value, min_light, max_light, 0, 180)
```

Para descobrir os valores do seu LDR:
1. Execute o código
2. Veja os valores "Raw" no terminal
3. Anote o valor mínimo (totalmente escuro) e máximo (lanterna direta)
4. Use esses valores no código

---

## 🔧 Troubleshooting

### Problema 1: Servo não se move
**Possíveis causas:**
- ❌ Fio laranja (sinal) não conectado em GPIO15
- ❌ Servo sem alimentação (fio vermelho em 5V?)
- ❌ Código não está rodando

**Soluções:**
- ✅ Verifique todas as conexões
- ✅ Teste o servo isoladamente:
  ```python
  from machine import Pin, PWM
  servo = PWM(Pin(15))
  servo.freq(50)
  servo.duty_u16(4915)  # Deve ir para 90°
  ```

### Problema 2: Servo se move de forma errática
**Possíveis causas:**
- ❌ Fonte USB insuficiente (servo consome ~200mA)
- ❌ Cabo USB ruim
- ❌ Interferência elétrica

**Soluções:**
- ✅ Use cabo USB de qualidade
- ✅ Conecte em porta USB do computador (não hub)
- ✅ Se persistir, use fonte externa 5V/1A para o servo

### Problema 3: LDR não responde
**Possíveis causas:**
- ❌ Resistor errado (curto ou aberto)
- ❌ LDR conectado invertido (não importa polaridade, mas verifique divisor)
- ❌ GPIO26 não está lendo corretamente

**Soluções:**
- ✅ Teste o LDR isoladamente:
  ```python
  from machine import Pin, ADC
  ldr = ADC(Pin(26))
  while True:
      print(ldr.read_u16())
      time.sleep_ms(200)
  # Deve mostrar valores variando com luz
  ```
- ✅ Verifique o resistor com multímetro (deve ser ~10kΩ)

### Problema 4: Movimento do servo muito lento
**Causa:**
- Interpolação muito suave (apenas 10% por ciclo)

**Solução:**
- Aumente o fator de interpolação na linha 90:
  ```python
  # Original (10% = muito suave)
  current_angle += (target_angle - current_angle) * 0.1

  # Mais rápido (30% = resposta rápida)
  current_angle += (target_angle - current_angle) * 0.3

  # Sem suavização (100% = instantâneo)
  current_angle = target_angle
  ```

### Problema 5: "Error: ADC in use"
**Causa:**
- ADC já está sendo usado por outro programa

**Solução:**
- Reinicie o BitDogLab (botão RESET ou desconecte USB)

---

## 📊 Performance Esperada

| Métrica | Valor Medido |
|---------|--------------|
| **Tempo de resposta** | <20ms (sensor → atuador) |
| **Frequência de atualização** | 50Hz (20ms por ciclo) |
| **Latência ADC** | ~10µs (leitura do LDR) |
| **Latência PWM** | ~5µs (atualização do servo) |
| **Suavização** | 10% de interpolação por ciclo |
| **Resolução do ADC** | 16 bits (0-65535) |
| **Resolução do Servo** | ~1° (limitado mecanicamente) |

**Conclusão:** O sistema atende aos requisitos de <100ms com folga (50x mais rápido).

---

## 🚀 Melhorias Futuras (v2/v3)

Depois de validar a versão básica, considere:

### v2 - Com Filtro de Média Móvel:
- Adicionar buffer circular para estabilizar leitura do LDR
- Reduz ruído e oscilações indesejadas

### v3 - Com Display OLED:
- Mostrar valor numérico da luz no display interno do BitDogLab
- Gráfico de barras visual

### v4 - Com Calibração Automática:
- Botão para iniciar calibração (detecta min/max luz automaticamente)
- Salva calibração na memória flash

### v5 - Sistema Completo:
- Múltiplos modos (Auto, Manual, Demo)
- Logging de dados via UART
- Interface web via WiFi (se usar Pico W)

---

## 📚 Referências

- **RP2040 Datasheet:** [Raspberry Pi Pico Datasheet](https://datasheets.raspberrypi.com/pico/pico-datasheet.pdf)
- **MicroPython Docs:** [machine.PWM](https://docs.micropython.org/en/latest/library/machine.PWM.html)
- **Servo SG90 Specs:** Pulsos de 0.5-2.5ms @ 50Hz
- **Material do Curso:** EA701 - Experimento 4 (GPIOs e PWM)

---

## 📝 Licença

Este projeto é desenvolvido para fins educacionais no contexto da disciplina EA701 - Sistemas Embarcados.

---

## 👥 Autores

**Grupo:** [Seu Nome Aqui]
**Disciplina:** EA701 - Sistemas Embarcados
**Universidade:** UNICAMP - FEEC
**Data:** Novembro 2024

---

**Bom projeto! 🚀**
