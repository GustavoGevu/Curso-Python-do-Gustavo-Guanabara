media_idade = 0
idade_mais_velho = 0
nome_velho = 0
quantas_mulheres_jovens = 0


for i in range(0,4):
    nome = str(input('Nome: '))
    idade = int(input('Idade: '))
    sexo = str(input('[M/F]: ')).upper()

    if(sexo == 'F' and 20 >= idade):
        quantas_mulheres_jovens += 1

    if(sexo == 'M' and idade_mais_velho < idade):
        nome_velho = nome
        idade_mais_velho = idade
        
    media_idade += idade

media_idade = media_idade/4
print(f'A média de idade do grupo é {media_idade} anos')
print(f'O Homen mais velho do grupo tem {idade_mais_velho} anos e se chama {nome_velho}')
print(f'Ao todo são {quantas_mulheres_jovens} com menos de 20 anos')
