"""
Girassol Robótico - Versão Simplificada
========================================
Versão mais simples do algoritmo de busca de luz.

Conceito:
- Varre de 0° a 180° procurando maior luz
- Vai para a posição de máxima luz
- Fica parado por 5 segundos
- Repete

Hardware:
- LDR em GPIO28 (terminal jacaré "ADC")
- Servo em GPIO2 (conector J5, SDA)

Autor: EA701 - Sistemas Embarcados
"""

from machine import Pin, ADC, PWM
import time

# Setup hardware
ldr = ADC(Pin(28))
servo = PWM(Pin(2))
servo.freq(50)

def angle_to_duty(angle):
    """Converte ângulo para duty cycle."""
    pulse_ms = 0.5 + (angle / 180.0) * 2.0
    return int((pulse_ms / 20.0) * 65535)

def set_angle(angle):
    """Move servo para ângulo."""
    servo.duty_u16(angle_to_duty(angle))

print("🌻 Girassol Robótico - Versão Simples")
print("Pressione Ctrl+C para parar\n")

# Centraliza servo
set_angle(90)
time.sleep(1)

cycle = 1

try:
    while True:
        print(f"\n=== Ciclo #{cycle} ===")

        # VARREDURA: Procura maior luz
        print("Varrendo (0° → 180°)...")
        max_light = 0
        best_angle = 90

        for angle in range(0, 181, 10):  # Passo de 10°
            set_angle(angle)
            time.sleep_ms(100)

            light = ldr.read_u16()

            if light > max_light:
                max_light = light
                best_angle = angle

            print(f"  {angle:3d}° → Luz: {light:5d}")

        # RASTREAMENTO: Vai para melhor posição
        print(f"\n✓ Maior luz em {best_angle}°")
        print(f"Apontando para {best_angle}°...")

        set_angle(best_angle)

        # AGUARDA: Fica parado por 5 segundos
        print("Mantendo posição por 5 segundos...")
        for i in range(5, 0, -1):
            light = ldr.read_u16()
            print(f"  [{i}s] Luz atual: {light:5d}")
            time.sleep(1)

        cycle += 1

except KeyboardInterrupt:
    print("\n\nParando...")
    set_angle(90)
    time.sleep(0.5)
    servo.deinit()
    print(f"✓ {cycle - 1} ciclos completados. Bye! 🌻")
