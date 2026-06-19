numeros = map(int, input().split())

positivos = [p for p in numeros if p > 0]

print(positivos)