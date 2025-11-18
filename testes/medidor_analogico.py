"""
Medidor Analógico de Luz - BitDogLab
=====================================
Projeto: Sensor LDR + Servo SG90
Objetivo: Criar um medidor analógico que exibe intensidade de luz
         através da posição de um servo motor (0-180°)

Hardware:
- BitDogLab (RP2040/RP2350)
- LDR (sensor de luz) conectado em GPIO28 (ADC2) - Terminal jacaré "ADC"
- Servo SG90 conectado em GPIO2 (PWM) - Conector J5 (pino SDA)
- Resistor 10kΩ no divisor de tensão do LDR

Autor: EA701 - Sistemas Embarcados
Data: Novembro 2024
"""

from machine import Pin, ADC, PWM
import time

# =============================================================================
# CONFIGURAÇÃO DE HARDWARE
# =============================================================================

# LDR conectado no ADC2 (GPIO28) - Terminal jacaré "ADC"
# Circuito: 3.3V → LDR → GPIO28 → Resistor 10kΩ → GND
ldr = ADC(Pin(28))

# Servo SG90 conectado no GPIO2 (PWM) - Conector J5 (pino SDA)
# Fio Vermelho → VSYS (5V) do terminal jacaré
# Fio Marrom → GND do terminal jacaré
# Fio Laranja → GPIO2 (conector J5, pino SDA)
servo = PWM(Pin(2))
servo.freq(50)  # Servo padrão: 50Hz (período de 20ms)

# =============================================================================
# FUNÇÕES AUXILIARES
# =============================================================================

def angle_to_duty(angle):
    """
    Converte ângulo do servo (0-180°) para duty cycle PWM de 16 bits.

    Servo SG90 especificações:
    - 0° = pulso de 0.5ms
    - 90° = pulso de 1.5ms
    - 180° = pulso de 2.5ms
    - Período = 20ms (50Hz)

    Duty cycle (16-bit) = (pulse_width / period) * 65535
    """
    pulse_ms = 0.5 + (angle / 180.0) * 2.0  # 0.5ms a 2.5ms
    duty = int((pulse_ms / 20.0) * 65535)    # Converte para 16-bit
    return duty

def map_range(value, in_min, in_max, out_min, out_max):
    """
    Mapeia um valor de uma faixa de entrada para uma faixa de saída.
    Similar à função map() do Arduino.
    """
    return (value - in_min) * (out_max - out_min) / (in_max - in_min) + out_min

# =============================================================================
# CONFIGURAÇÃO INICIAL
# =============================================================================

# Posiciona servo no centro (90°) ao iniciar
current_angle = 90.0
servo.duty_u16(angle_to_duty(int(current_angle)))
time.sleep(0.5)

print("=" * 50)
print("Medidor Analógico de Luz - INICIADO")
print("=" * 50)
print("LDR: GPIO28 (ADC2) - Terminal jacaré 'ADC'")
print("Servo: GPIO2 (PWM 50Hz) - Conector J5 (SDA)")
print("Pressione Ctrl+C para parar")
print("-" * 50)

# =============================================================================
# LOOP PRINCIPAL
# =============================================================================

try:
    while True:
        # 1. Ler valor do LDR (0-65535 para ADC de 16 bits)
        light_value = ldr.read_u16()

        # 2. Mapear valor de luz para ângulo do servo (0-180°)
        target_angle = map_range(light_value, 0, 65535, 0, 180)

        # 3. Aplicar suavização de movimento (interpolação linear)
        # Move 10% da distância restante a cada ciclo (evita saltos bruscos)
        current_angle += (target_angle - current_angle) * 0.1

        # 4. Atualizar posição do servo
        servo.duty_u16(angle_to_duty(int(current_angle)))

        # 5. Exibir informações de debug (a cada 10 ciclos = 200ms)
        if int(time.ticks_ms() / 200) % 10 == 0:
            light_percent = (light_value / 65535.0) * 100
            print(f"Luz: {light_percent:5.1f}%  |  Ângulo: {int(current_angle):3d}°  |  Raw: {light_value:5d}")

        # 6. Aguardar próximo ciclo (50Hz = 20ms)
        time.sleep_ms(20)

except KeyboardInterrupt:
    # Finalização limpa ao pressionar Ctrl+C
    print("\n" + "-" * 50)
    print("Encerrando...")
    servo.duty_u16(angle_to_duty(90))  # Retorna servo ao centro
    time.sleep(0.3)
    servo.deinit()  # Desliga PWM
    print("Servo desligado. Programa finalizado.")
    print("=" * 50)
