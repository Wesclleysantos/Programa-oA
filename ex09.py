n = int(input())

primos = [p for p in range(2, n + 1) if not [i for i in range(2, p) if p % i == 0]]

print(primos)