nome = str(input('Dijite seu nome: ')).strip()
print(f'Seu nome contem quantas letras A:  {nome.upper().count("A")}')
print(f'A letra A apareceu primeiro na posição: {nome.upper().find("A")+1}')
print(f'Seu nome contem quantas letras A: {nome.upper().rfind("A")+1}')

