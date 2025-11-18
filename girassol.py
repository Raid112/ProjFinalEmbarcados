"""
Girassol Robótico - BitDogLab
==============================
Projeto: Sistema de Rastreamento de Luz com Busca Ativa

Conceito:
O servo realiza varredura automática para BUSCAR a posição com maior
intensidade de luz, simulando o comportamento de um girassol que segue
o sol. Após encontrar o ponto de máxima luz, o servo "trava" nessa
posição por alguns segundos antes de fazer uma nova varredura.

Algoritmo:
1. Fase de VARREDURA: Servo varre de 0° a 180°
2. Durante varredura: Registra em qual ângulo tem MAIS luz
3. Fase de RASTREAMENTO: Volta para o ângulo de máxima luz
4. AGUARDA por X segundos nessa posição
5. Repete o ciclo

Hardware:
- BitDogLab (RP2040/RP2350)
- LDR conectado em GPIO28 (Terminal jacaré "ADC")
- Servo SG90 conectado em GPIO2 (Conector J5, pino SDA)
- Resistor 10kΩ no divisor de tensão do LDR

Aplicação Prática:
- Rastreador solar para painéis fotovoltaicos
- Sistema de iluminação que busca luz natural
- Demonstração de algoritmo de otimização/busca

Autor: EA701 - Sistemas Embarcados
Data: Novembro 2024
"""

from machine import Pin, ADC, PWM
import time

# =============================================================================
# CONFIGURAÇÃO DE HARDWARE
# =============================================================================

# LDR conectado no ADC2 (GPIO28) - Terminal jacaré "ADC"
ldr = ADC(Pin(28))

# Servo SG90 conectado no GPIO2 (PWM) - Conector J5 (pino SDA)
servo = PWM(Pin(2))
servo.freq(50)  # 50Hz para servo padrão

# =============================================================================
# PARÂMETROS DE CONFIGURAÇÃO
# =============================================================================

# Parâmetros da varredura
SCAN_START = 0          # Ângulo inicial da varredura (graus)
SCAN_END = 180          # Ângulo final da varredura (graus)
SCAN_STEP = 5           # Incremento de ângulo em cada passo (graus)
SCAN_DELAY_MS = 100     # Delay entre cada passo da varredura (ms)

# Parâmetros do rastreamento
TRACK_TIME_SEC = 5      # Tempo que fica travado no ponto de máxima luz (segundos)
SAMPLES_PER_ANGLE = 3   # Número de leituras para fazer média em cada ângulo

# Parâmetros de movimento
MOVE_DELAY_MS = 20      # Delay entre passos ao mover para posição alvo (ms)

# =============================================================================
# FUNÇÕES AUXILIARES
# =============================================================================

def angle_to_duty(angle):
    """
    Converte ângulo do servo (0-180°) para duty cycle PWM de 16 bits.
    Servo SG90: 0.5ms = 0°, 1.5ms = 90°, 2.5ms = 180°
    """
    pulse_ms = 0.5 + (angle / 180.0) * 2.0
    duty = int((pulse_ms / 20.0) * 65535)
    return duty


def set_servo_angle(angle):
    """Move o servo para um ângulo específico (0-180°)."""
    angle = max(0, min(180, angle))  # Limita entre 0 e 180
    servo.duty_u16(angle_to_duty(angle))


def move_servo_smooth(current_angle, target_angle, step=2):
    """
    Move o servo suavemente de current_angle até target_angle.
    Retorna o ângulo final alcançado.
    """
    if current_angle < target_angle:
        # Movendo para frente
        for angle in range(current_angle, target_angle + 1, step):
            set_servo_angle(angle)
            time.sleep_ms(MOVE_DELAY_MS)
    else:
        # Movendo para trás
        for angle in range(current_angle, target_angle - 1, -step):
            set_servo_angle(angle)
            time.sleep_ms(MOVE_DELAY_MS)

    # Garante que chegou no alvo
    set_servo_angle(target_angle)
    return target_angle


def read_light_average(samples=SAMPLES_PER_ANGLE):
    """
    Lê o sensor LDR múltiplas vezes e retorna a média.
    Isso reduz ruído e melhora a precisão.
    """
    total = 0
    for _ in range(samples):
        total += ldr.read_u16()
        time.sleep_ms(5)
    return total // samples


def display_light_bar(light_value, max_light):
    """Cria uma barra visual da intensidade de luz."""
    if max_light > 0:
        ratio = light_value / max_light
    else:
        ratio = 0

    num_blocks = int(ratio * 30)
    bar = "█" * num_blocks + "░" * (30 - num_blocks)
    return bar


# =============================================================================
# FUNÇÕES PRINCIPAIS
# =============================================================================

def scan_for_light():
    """
    Realiza varredura completa de 0° a 180° procurando o ponto de máxima luz.

    Retorna:
        tuple: (best_angle, max_light, scan_data)
        - best_angle: ângulo onde foi detectada a maior luz
        - max_light: valor da luz nesse ângulo
        - scan_data: lista de tuplas (ângulo, luz) com todos os pontos
    """
    print("\n" + "=" * 70)
    print("🔍 FASE DE VARREDURA - Procurando fonte de luz...")
    print("=" * 70)

    scan_data = []
    max_light = 0
    best_angle = 90  # Default para centro se não encontrar nada

    # Varre de SCAN_START até SCAN_END
    for angle in range(SCAN_START, SCAN_END + 1, SCAN_STEP):
        # Move servo para a posição
        set_servo_angle(angle)
        time.sleep_ms(SCAN_DELAY_MS)

        # Lê a luz (com média para reduzir ruído)
        light = read_light_average()

        # Armazena o resultado
        scan_data.append((angle, light))

        # Atualiza máximo se encontrou mais luz
        if light > max_light:
            max_light = light
            best_angle = angle

        # Exibe progresso
        percent = (light / 65535.0) * 100
        bar = display_light_bar(light, 65535)
        marker = " ◄── MÁXIMO!" if light == max_light else ""
        print(f"  {angle:3d}° │ {light:5d} ({percent:5.1f}%) │ {bar}{marker}")

    print("-" * 70)
    print(f"✓ Varredura completa!")
    print(f"  Maior luz encontrada: {max_light:5d} ({(max_light/65535.0)*100:.1f}%)")
    print(f"  Melhor ângulo: {best_angle}°")
    print("=" * 70)

    return best_angle, max_light, scan_data


def track_light(target_angle, duration_sec):
    """
    Posiciona o servo no ângulo de máxima luz e mantém por um tempo.

    Args:
        target_angle: ângulo para onde apontar
        duration_sec: tempo para ficar nessa posição (segundos)
    """
    print("\n" + "=" * 70)
    print(f"🌻 FASE DE RASTREAMENTO - Apontando para {target_angle}°")
    print("=" * 70)

    # Move suavemente para a posição alvo
    print(f"Movendo para posição de máxima luz ({target_angle}°)...")
    current_angle = SCAN_START  # Assume que está no início
    move_servo_smooth(current_angle, target_angle, step=3)

    print(f"✓ Posicionado em {target_angle}°")
    print(f"Mantendo posição por {duration_sec} segundos...")
    print()

    # Monitora a luz enquanto está parado
    start_time = time.time()
    countdown = duration_sec

    while countdown > 0:
        light = read_light_average(samples=1)
        percent = (light / 65535.0) * 100
        bar = display_light_bar(light, 65535)

        print(f"  [{countdown:2d}s] Ângulo: {target_angle:3d}° │ Luz: {light:5d} ({percent:5.1f}%) │ {bar}")

        time.sleep(1)
        countdown -= 1

    print()
    print("=" * 70)


def analyze_scan_data(scan_data):
    """
    Analisa os dados da varredura e exibe estatísticas interessantes.

    Args:
        scan_data: lista de tuplas (ângulo, luz)
    """
    if not scan_data:
        return

    print("\n" + "=" * 70)
    print("📊 ANÁLISE DOS DADOS DA VARREDURA")
    print("=" * 70)

    # Calcula estatísticas
    angles = [d[0] for d in scan_data]
    lights = [d[1] for d in scan_data]

    min_light = min(lights)
    max_light = max(lights)
    avg_light = sum(lights) // len(lights)

    min_angle = angles[lights.index(min_light)]
    max_angle = angles[lights.index(max_light)]

    # Exibe estatísticas
    print(f"  Total de pontos medidos: {len(scan_data)}")
    print(f"  Luz MÍNIMA: {min_light:5d} ({(min_light/65535.0)*100:5.1f}%) no ângulo {min_angle}°")
    print(f"  Luz MÁXIMA: {max_light:5d} ({(max_light/65535.0)*100:5.1f}%) no ângulo {max_angle}°")
    print(f"  Luz MÉDIA:  {avg_light:5d} ({(avg_light/65535.0)*100:5.1f}%)")
    print(f"  Contraste:  {max_light - min_light:5d} ({((max_light - min_light)/65535.0)*100:.1f}%)")

    # Detecta regiões de alta luz (>80% do máximo)
    threshold = max_light * 0.8
    high_light_regions = [(a, l) for a, l in scan_data if l >= threshold]

    if high_light_regions:
        print(f"\n  Regiões com alta intensidade (>80% do máximo):")
        for angle, light in high_light_regions:
            print(f"    {angle:3d}° → {light:5d} ({(light/65535.0)*100:5.1f}%)")

    print("=" * 70)


# =============================================================================
# PROGRAMA PRINCIPAL
# =============================================================================

def main():
    """Função principal do programa."""

    print("\n" * 2)
    print("╔" + "═" * 68 + "╗")
    print("║" + " " * 68 + "║")
    print("║" + "  🌻 GIRASSOL ROBÓTICO - Sistema de Rastreamento de Luz  ".center(68) + "║")
    print("║" + " " * 68 + "║")
    print("╚" + "═" * 68 + "╝")
    print()
    print("Projeto: Mini-Projeto EA701 - Sistemas Embarcados")
    print("Conceito: Algoritmo de busca ativa + rastreamento de fonte luminosa")
    print()
    print("Hardware:")
    print("  - LDR (GPIO28) → Terminal jacaré 'ADC'")
    print("  - Servo (GPIO2) → Conector J5 (SDA)")
    print()
    print("Modo de operação:")
    print("  1. VARREDURA: Servo busca posição com mais luz (0° → 180°)")
    print("  2. RASTREAMENTO: Servo aponta para fonte de luz")
    print("  3. AGUARDA: Mantém posição por alguns segundos")
    print("  4. REPETE o ciclo")
    print()
    print("Pressione Ctrl+C para parar")
    print("=" * 70)

    input("\nPressione ENTER para iniciar...")

    # Centraliza servo inicialmente
    print("\nInicializando... Centralizando servo em 90°")
    set_servo_angle(90)
    time.sleep(1)

    cycle_count = 1

    try:
        while True:
            print("\n" * 2)
            print("╔" + "═" * 68 + "╗")
            print("║" + f" CICLO #{cycle_count} ".center(68) + "║")
            print("╚" + "═" * 68 + "╝")

            # FASE 1: Varredura
            best_angle, max_light, scan_data = scan_for_light()

            # Análise dos dados (opcional, pode comentar se quiser mais rápido)
            analyze_scan_data(scan_data)

            # FASE 2: Rastreamento
            track_light(best_angle, TRACK_TIME_SEC)

            print(f"\n✓ Ciclo #{cycle_count} completo!")
            print(f"Aguardando 2 segundos antes do próximo ciclo...")
            time.sleep(2)

            cycle_count += 1

    except KeyboardInterrupt:
        # Finalização limpa
        print("\n\n" + "=" * 70)
        print("PROGRAMA INTERROMPIDO PELO USUÁRIO")
        print("=" * 70)
        print(f"Total de ciclos completados: {cycle_count - 1}")
        print("\nFinalizando...")
        print("  - Centralizando servo em 90°...")
        set_servo_angle(90)
        time.sleep(0.5)
        print("  - Desligando PWM...")
        servo.deinit()
        print("\n✓ Programa finalizado com sucesso!")
        print("=" * 70)
        print("\nObrigado por usar o Girassol Robótico! 🌻")
        print("=" * 70)


# =============================================================================
# EXECUÇÃO
# =============================================================================

if __name__ == "__main__":
    main()
