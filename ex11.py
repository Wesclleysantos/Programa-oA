notas = [float(x) for x in input().split()]

acima = [n for n in notas if n > 5]

print(len(acima))