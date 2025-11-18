"""
Teste do Servo SG90 - BitDogLab
================================
Programa simples para testar se o servo está funcionando corretamente.

Hardware:
- Servo SG90 conectado em GPIO2 (Conector J5, pino SDA)
- Fio Vermelho → VSYS (5V) do terminal jacaré
- Fio Marrom → GND do terminal jacaré
- Fio Laranja → GPIO2 (J5, SDA)

O que este programa faz:
1. Move o servo para 0° e espera 2 segundos
2. Move o servo para 90° e espera 2 segundos
3. Move o servo para 180° e espera 2 segundos
4. Repete o ciclo continuamente

Use este programa para:
- Verificar se o servo está conectado corretamente
- Testar a faixa de movimento completa (0-180°)
- Identificar problemas de alimentação ou conexão

Autor: EA701 - Sistemas Embarcados
Data: Novembro 2024
"""

from machine import Pin, PWM
import time

print("=" * 60)
print("TESTE DO SERVO SG90")
print("=" * 60)
print("Conexões:")
print("  - Fio Vermelho (Power) → VSYS (5V) terminal jacaré")
print("  - Fio Marrom (Ground)  → GND terminal jacaré")
print("  - Fio Laranja (Signal) → GPIO2 (Conector J5, pino SDA)")
print("-" * 60)
print("O servo vai mover entre 0°, 90° e 180° continuamente.")
print("Pressione Ctrl+C para parar")
print("=" * 60)
print()

# Configuração do servo no GPIO2 (Conector J5, pino SDA)
servo = PWM(Pin(2))
servo.freq(50)  # Servo padrão trabalha em 50Hz (período de 20ms)


def angle_to_duty(angle):
    """
    Converte ângulo (0-180°) para duty cycle PWM de 16 bits.

    Servo SG90:
    - 0° = pulso de 0.5ms → duty ~1638
    - 90° = pulso de 1.5ms → duty ~4915
    - 180° = pulso de 2.5ms → duty ~8192
    """
    pulse_ms = 0.5 + (angle / 180.0) * 2.0
    duty = int((pulse_ms / 20.0) * 65535)
    return duty


def move_servo(angle, name=""):
    """Move o servo para um ângulo específico e exibe no terminal."""
    duty = angle_to_duty(angle)
    servo.duty_u16(duty)
    print(f"► Movendo para {angle:3d}°  {name:15s}  (duty: {duty:5d})")


# Testa posição inicial
print("Iniciando teste...")
print()

try:
    # Loop infinito de teste
    cycle = 1

    while True:
        print(f"Ciclo #{cycle}")
        print("-" * 60)

        # Posição 0° (mínimo)
        move_servo(0, "(Mínimo)")
        time.sleep(2)

        # Posição 90° (centro)
        move_servo(90, "(Centro)")
        time.sleep(2)

        # Posição 180° (máximo)
        move_servo(180, "(Máximo)")
        time.sleep(2)

        print()
        cycle += 1

except KeyboardInterrupt:
    # Finalização ao pressionar Ctrl+C
    print()
    print("-" * 60)
    print("Teste interrompido pelo usuário.")
    print("Retornando servo para posição central (90°)...")
    move_servo(90, "(Centro)")
    time.sleep(0.5)

    # Desliga o PWM
    servo.deinit()
    print("PWM desligado.")
    print("=" * 60)
    print("Teste finalizado com sucesso!")
    print("=" * 60)
