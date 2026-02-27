nome = str(input('Digite seu nome: ')).strip()
print(f'Seu nome em Maiusculo fica {nome.upper()} ')
print(f'Seu nome em Minusculo fica {nome.lower()} ')
print(f'Seu nome completo é {nome} e tem {len(nome) - nome.count(" ")} letras')
print(f'Seu primeiro nome tem {nome.find(" ")} letras')

'''ou
contador = 0
for i in range(100):
    if (nome[i] == ' '):
        break
    else:
        contador += 1 
print(f'Seu primeiro nome tem {contador} letras')

ou
separa = nome.split()
print(f'Seu primeiro nome tem {len(separa[0])} letras')'''
