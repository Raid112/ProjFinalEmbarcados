"""
Teste de Varredura do Servo - BitDogLab
========================================
Programa que faz o servo varrer suavemente de 0° a 180° e volta.

Hardware:
- Servo SG90 conectado em GPIO2 (Conector J5, pino SDA)
- Fio Vermelho → VSYS (5V) do terminal jacaré
- Fio Marrom → GND do terminal jacaré
- Fio Laranja → GPIO2 (J5, SDA)

O que este programa faz:
1. Move o servo SUAVEMENTE de 0° até 180° (subindo)
2. Move o servo SUAVEMENTE de 180° até 0° (descendo)
3. Repete continuamente

Velocidade configurável para ver o movimento fluido.

Autor: EA701 - Sistemas Embarcados
Data: Novembro 2024
"""

from machine import Pin, PWM
import time

print("=" * 60)
print("TESTE DE VARREDURA DO SERVO (0° → 180° → 0°)")
print("=" * 60)
print("Conexões:")
print("  - Fio Vermelho → VSYS (5V) terminal jacaré")
print("  - Fio Marrom   → GND terminal jacaré")
print("  - Fio Laranja  → GPIO2 (J5, SDA)")
print("-" * 60)
print("O servo vai varrer suavemente de 0° a 180° e voltar.")
print("Pressione Ctrl+C para parar")
print("=" * 60)
print()

# Configuração do servo
servo = PWM(Pin(2))
servo.freq(50)

# Parâmetros de varredura
DELAY_MS = 20  # Delay entre cada passo (20ms = 50Hz)
STEP = 2       # Incremento de ângulo (2° por passo = 90 passos total)


def angle_to_duty(angle):
    """Converte ângulo para duty cycle."""
    pulse_ms = 0.5 + (angle / 180.0) * 2.0
    duty = int((pulse_ms / 20.0) * 65535)
    return duty


def set_angle(angle):
    """Move servo para ângulo específico."""
    servo.duty_u16(angle_to_duty(angle))


print("Iniciando varredura...")
print()

try:
    sweep_count = 1

    while True:
        # Varredura ascendente: 0° → 180°
        print(f"Varredura #{sweep_count} - Subindo (0° → 180°)...", end="")
        for angle in range(0, 181, STEP):
            set_angle(angle)
            time.sleep_ms(DELAY_MS)
        print(" ✓")

        time.sleep(0.5)  # Pausa no topo

        # Varredura descendente: 180° → 0°
        print(f"Varredura #{sweep_count} - Descendo (180° → 0°)...", end="")
        for angle in range(180, -1, -STEP):
            set_angle(angle)
            time.sleep_ms(DELAY_MS)
        print(" ✓")

        time.sleep(0.5)  # Pausa no fundo

        sweep_count += 1
        print()

except KeyboardInterrupt:
    print()
    print("-" * 60)
    print("Teste interrompido.")
    print("Centralizando servo em 90°...")
    set_angle(90)
    time.sleep(0.5)
    servo.deinit()
    print("PWM desligado.")
    print("=" * 60)
    print(f"Total de varreduras realizadas: {sweep_count - 1}")
    print("Teste finalizado!")
    print("=" * 60)
