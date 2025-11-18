"""
Teste do Sensor LDR - BitDogLab
================================
Programa para testar se o LDR está funcionando corretamente.

Hardware:
- LDR conectado em GPIO28 (Terminal jacaré "ADC")
- Circuito: 3.3V → LDR → GPIO28 → Resistor 10kΩ → GND

O que este programa faz:
- Lê continuamente o valor do LDR
- Mostra o valor bruto (0-65535)
- Mostra o valor em porcentagem (0-100%)
- Mostra a tensão aproximada (0-3.3V)
- Atualiza a cada 200ms

Use este programa para:
- Verificar se o LDR está conectado corretamente
- Calibrar os valores mínimo e máximo de luz
- Testar o divisor de tensão

Autor: EA701 - Sistemas Embarcados
Data: Novembro 2024
"""

from machine import Pin, ADC
import time

print("=" * 70)
print("TESTE DO SENSOR LDR (Light Dependent Resistor)")
print("=" * 70)
print("Conexões:")
print("  - 3.3V (terminal jacaré) → LDR → GPIO28 (ADC) → Resistor 10kΩ → GND")
print("-" * 70)
print("Cubra o LDR com a mão para ver o valor DIMINUIR")
print("Ilumine o LDR com lanterna para ver o valor AUMENTAR")
print("Pressione Ctrl+C para parar")
print("=" * 70)
print()

# Configuração do LDR no GPIO28 (Terminal "ADC")
ldr = ADC(Pin(28))

# Variáveis para rastrear mínimo e máximo
valor_min = 65535
valor_max = 0

print("Aguarde 3 segundos para estabilização...")
time.sleep(3)
print()
print("Lendo valores do LDR:")
print("-" * 70)
print(f"{'Leitura':>10s} | {'Tensão':>8s} | {'%':>6s} | {'Barra Visual':30s}")
print("-" * 70)

try:
    contador = 0

    while True:
        # Lê o valor do LDR (16 bits: 0-65535)
        valor = ldr.read_u16()

        # Atualiza valores mínimo e máximo
        if valor < valor_min:
            valor_min = valor
        if valor > valor_max:
            valor_max = valor

        # Calcula tensão aproximada (0-3.3V)
        tensao = (valor / 65535.0) * 3.3

        # Calcula porcentagem
        percentual = (valor / 65535.0) * 100

        # Cria barra visual
        num_blocos = int((percentual / 100.0) * 30)
        barra = "█" * num_blocos + "░" * (30 - num_blocos)

        # Exibe valores
        print(f"{valor:10d} | {tensao:6.2f}V | {percentual:5.1f}% | {barra}")

        # A cada 20 leituras, mostra estatísticas
        contador += 1
        if contador % 20 == 0:
            print("-" * 70)
            print(f"Estatísticas: Min={valor_min:5d}  Max={valor_max:5d}  "
                  f"Range={valor_max - valor_min:5d}")
            print("-" * 70)

        time.sleep(0.2)  # 5 leituras por segundo

except KeyboardInterrupt:
    print()
    print("=" * 70)
    print("Teste interrompido.")
    print()
    print("RESUMO FINAL:")
    print(f"  Valor MÍNIMO detectado: {valor_min:5d} ({(valor_min/65535.0)*100:5.1f}%)")
    print(f"  Valor MÁXIMO detectado: {valor_max:5d} ({(valor_max/65535.0)*100:5.1f}%)")
    print(f"  Faixa de operação:      {valor_max - valor_min:5d}")
    print()

    # Recomendações de calibração
    if (valor_max - valor_min) < 20000:
        print("⚠️  AVISO: Faixa muito pequena!")
        print("    - Verifique se o resistor é 10kΩ")
        print("    - Tente resistor de 4.7kΩ para maior sensibilidade")
    else:
        print("✓  Faixa adequada para o projeto!")

    print()
    print("Valores para calibração no código principal:")
    print(f"  min_light = {valor_min}")
    print(f"  max_light = {valor_max}")
    print("=" * 70)
    print("Teste finalizado!")
    print("=" * 70)
