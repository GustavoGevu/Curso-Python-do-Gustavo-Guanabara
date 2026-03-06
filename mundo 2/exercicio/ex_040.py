nota_1 = float(input('Digite sua Primeira nota: '))
nota_2 = float(input('Digite sua Segunda nota: '))

media = (nota_1+nota_2)/2

if(media >= 7):
    print(f'Com a media {media} você foi APROVADO')
elif(media >= 5 and media <= 7):
    print(f'Com a media {media} você esta de RECUPERAÇÃO')
else:
    print(f'Com a media {media} você foi REPROVADO')
