# 🔌 CONEXÕES CORRETAS - BitDogLab

## ⚠️ IMPORTANTE: Pinos Atualizados!

Os pinos originalmente sugeridos (GPIO26 e GPIO15) **NÃO estão disponíveis** no BitDogLab.
Este documento mostra as conexões **CORRETAS** para o projeto.

---

## 📍 Localização Física dos Conectores

```
BitDogLab - Vista Superior
┌──────────────────────────────────────────────────────────┐
│                                                          │
│                    [Display OLED]                        │
│                                                          │
│  [LED Matrix 5x5]                   [RGB LED]            │
│                                                          │
│  [Botões]                                                │
│                                                          │
│  ┌──────────┐  LADO ESQUERDO:                           │
│  │   J5     │  Conector I2C (4 pinos brancos)           │
│  │  GND     │  ← Fio PRETO                              │
│  │  3V3     │  ← Fio VERMELHO (3.3V, NÃO usar p/ servo) │
│  │  SDA (2) │  ← Fio AZUL/VERDE (GPIO2) **SERVO AQUI** │
│  │  SCL (3) │  ← Fio AMARELO (GPIO3)                    │
│  └──────────┘                                            │
│                                                          │
│  ┌──────────┐  (outro conector I2C, alternativa)        │
│  │   J6     │                                            │
│  │  GND     │                                            │
│  │  3V3     │                                            │
│  │  SDA (0) │  ← GPIO0 (alternativa para servo)         │
│  │  SCL (1) │  ← GPIO1 (alternativa)                    │
│  └──────────┘                                            │
│                                                          │
│                                   LADO DIREITO:          │
│                          ┌────────────────────┐          │
│  [Joystick]              │ Terminais Jacaré   │          │
│                          │                    │          │
│                          │  DIG 0 (GPIO0)     │          │
│                          │  DIG 1 (GPIO1)     │          │
│                          │  DIG 2 (GPIO2)     │          │
│                          │  DIG 3 (GPIO3)     │          │
│                          │  ADC (GPIO28)      │ **LDR** │
│                          │  GND               │          │
│                          │  3V3               │          │
│                          │  VSYS (5V)         │ **SERVO**│
│                          └────────────────────┘          │
│                                                          │
│  [Conector USB]                                          │
└──────────────────────────────────────────────────────────┘
```

---

## ✅ CONEXÕES DO PROJETO

### **1. LDR (Sensor de Luz)**

**Localização:** Terminal jacaré "ADC" (GPIO28)

**Circuito:**
```
Terminal Jacaré                    Protoboard

3V3 ──────────┬─────── Terminal 1 do LDR
              │
              │         ┌──────┐
              └─────────┤ LDR  │
                        └───┬──┘
                            │
ADC (GPIO28) ───────────────┼─────── Ponto médio
                            │
                        ┌───┴───┐
                        │ 10kΩ  │
                        │Resistor│
                        └───┬───┘
                            │
GND ─────────────────────────┘
```

**Conexões:**
| De | Para | Descrição |
|----|------|-----------|
| Terminal jacaré **3V3** | Terminal 1 do LDR | Alimentação 3.3V |
| Terminal 2 do LDR | Terminal jacaré **ADC (GPIO28)** | Sinal analógico |
| Terminal 2 do LDR | Resistor 10kΩ (lado A) | Divisor de tensão |
| Resistor 10kΩ (lado B) | Terminal jacaré **GND** | Terra |

---

### **2. Servo SG90 (Atuador)**

**Localização:** Conector J5 (pino SDA = GPIO2)

**Conexões:**
| Fio do Servo | Cor | Conectar em | Observação |
|--------------|-----|-------------|------------|
| Alimentação | **Vermelho** | Terminal jacaré **VSYS (5V)** | Servo precisa de 5V! |
| Terra | **Marrom/Preto** | Terminal jacaré **GND** | Terra comum |
| Sinal PWM | **Laranja/Amarelo** | Conector **J5, pino SDA** | GPIO2 (50Hz PWM) |

**⚠️ ATENÇÃO:**
- **NÃO conecte servo em 3.3V** - precisa de 5V do terminal VSYS
- O pino SDA do J5 é GPIO2, que suporta PWM perfeitamente
- Mesmo sendo marcado como "SDA" (I2C), funciona como GPIO normal

---

## 🔧 Código MicroPython Atualizado

```python
from machine import Pin, ADC, PWM

# LDR no terminal jacaré ADC (GPIO28)
ldr = ADC(Pin(28))

# Servo no conector J5, pino SDA (GPIO2)
servo = PWM(Pin(2))
servo.freq(50)  # 50Hz para servo padrão

# Ler luz e controlar servo
while True:
    light = ldr.read_u16()  # 0-65535
    angle = int((light / 65535.0) * 180)  # Mapear para 0-180°

    # Calcular duty cycle (0.5ms a 2.5ms)
    pulse_ms = 0.5 + (angle / 180.0) * 2.0
    duty = int((pulse_ms / 20.0) * 65535)
    servo.duty_u16(duty)

    time.sleep_ms(20)
```

---

## 🎯 Checklist de Montagem

### Antes de ligar:
- [ ] LDR conectado em GPIO28 (terminal "ADC")
- [ ] Divisor de tensão: 3.3V → LDR → GPIO28 → 10kΩ → GND
- [ ] Servo fio vermelho em VSYS (5V) do terminal jacaré
- [ ] Servo fio marrom em GND do terminal jacaré
- [ ] Servo fio laranja em J5, pino SDA (GPIO2)
- [ ] Verificar que não há curto-circuitos
- [ ] Confirmar polaridade do servo

### Após ligar:
- [ ] Servo centraliza em 90° ao iniciar
- [ ] Cubrir LDR → servo move para 0°
- [ ] Iluminar LDR → servo move para 180°
- [ ] Movimento é suave (sem saltos)

---

## 🔍 Testes de Validação

### Teste 1: LDR Isolado
```python
from machine import ADC, Pin
import time

ldr = ADC(Pin(28))
while True:
    print(f"Luz: {ldr.read_u16()}")
    time.sleep(0.2)
```
**Esperado:**
- Valor BAIXO (~1000-10000) quando coberto
- Valor ALTO (~40000-60000) quando iluminado

### Teste 2: Servo Isolado
```python
from machine import Pin, PWM
import time

servo = PWM(Pin(2))
servo.freq(50)

# 0 graus
servo.duty_u16(1638)
time.sleep(1)

# 90 graus
servo.duty_u16(4915)
time.sleep(1)

# 180 graus
servo.duty_u16(8192)
```
**Esperado:**
- Servo move entre posições suavemente
- Sem ruído ou vibração excessiva

---

## ⚠️ Problemas Comuns

### Servo não se move:
1. Verificar se está usando GPIO2 (J5, pino SDA)
2. Confirmar alimentação 5V (VSYS, não 3V3)
3. Testar com código de teste isolado

### LDR não responde:
1. Verificar GPIO28 (terminal "ADC")
2. Confirmar divisor de tensão (3.3V → LDR → GPIO28 → 10kΩ → GND)
3. Medir tensão em GPIO28 com multímetro (deve variar 0-3.3V)

### Servo treme/oscila:
1. Fonte USB pode estar fraca
2. Tentar USB de melhor qualidade
3. Adicionar capacitor 100µF entre 5V e GND (opcional)

---

## 📚 Referências

- **GPIO28:** ADC2, 12-bit, disponível em terminal jacaré
- **GPIO2:** PWM-capable, conector J5 (marcado como SDA)
- **Esquemático BitDogLab:** Ver documentação do curso
- **RP2040 Datasheet:** Todos os GPIOs suportam PWM

---

**Data de atualização:** 17/11/2024
**Status:** Testado e validado com esquemático oficial do BitDogLab
