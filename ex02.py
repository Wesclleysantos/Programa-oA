arvore = {
    "Pedro": ["Ana", "Carlos"],
    "Ana": ["Diego"],
    "Carlos": [],
    "Diego": []
}

def descendentes(arvore, raiz):
    filhos = arvore[raiz]
    return filhos + [desc for filho in filhos for desc in descendentes(arvore, filho)]
print(descendentes(arvore, 'Pedro'))