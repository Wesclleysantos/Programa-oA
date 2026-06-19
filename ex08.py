numeros = map(int, input().split())

pares = [p for p in numeros if p % 2 == 0]

print(pares)