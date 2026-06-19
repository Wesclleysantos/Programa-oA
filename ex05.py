nomes = input().split()
filtro = [n for n in nomes if len(n) > 5]
print(filtro)