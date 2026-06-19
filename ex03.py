def achatar(lista):
    resultado = []
    for elemento in lista:
        if isinstance(elemento, list):
            resultado += achatar(elemento)  # recursão
        else:
            resultado.append(elemento)      # é número, adiciona
    return resultado

print(achatar([1, 2, [4, 2], 5, [2, [1, 2, 3], [[1]]], 8]))

def achatar(lista):
    return [elemento for sublista in lista
                     for elemento in (achatar(sublista) 
                                      if isinstance(sublista, list) 
                                      else [sublista])]

print(achatar([1, 2, [4, 2], 5, [2, [1, 2, 3], [[1]]], 8]))