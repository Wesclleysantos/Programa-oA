texto = input()

vogais = [c for c in texto if c.lower() in 'aeiou']

print(len(vogais))