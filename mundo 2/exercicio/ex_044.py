print('='*50)
valor = float(input('Digite o valor das comprar: '))
print('Escolha a forma de :\n[1] à vista dinheiro/cheque\n[2] à vista no cartão\n[3] no cartão 2X\n[4] no cartão 3X ou mais')
opcao = int(input('Digite o numero da opção: '))
if(opcao == 1):
    print(f'Pagando a vista no dinheiro ganha 10% de desconto ficando assim de {valor:.2f}$ para {valor*0.9:.2f}$')
elif(opcao == 2):
    print(f'Pagando a vista no cartão ganha 5% de desconto ficando assim de {valor:.2f}$ para {valor*0.95:.2f}$')
elif(opcao == 3):
    print(f'Pagando no cartão 2X fica duas parcelas de {valor/2:.2f} sem juros onde o total a pagar é {valor:.2f}$')
elif(opcao == 4):
    parcelas = int(input('Quantas parcelas: '))
    print(f'Pagando {parcelas}X fica o valor com 30% de juros assim o valor de {valor:.2f}$ vai para {valor*1.3:.2f}$, pagando {valor*1.3/parcelas:.2f}')
else:
    print('opção não reconhecida')