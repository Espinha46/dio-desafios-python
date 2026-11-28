# Desafio DIO: Classificação de Ordem em Python
# Trilha: Santander Dados com Python e IA

valores = input().split()
primeiro, segundo, terceiro = map(int, valores)

if primeiro < segundo < terceiro:
    print("CRESCENTE")
elif primeiro > segundo > terceiro:
    print("DECRESCENTE")
else:
    print("DESORDENADO")
