peso = float(input('Qual o seu peso em KG: '))
altura = float(input('Qual a sua altura em M: '))
imc = peso/altura**2

if(imc < 18.5):
    print('Abaixo do peso')
elif(imc < 25):
    print('Peso normal')
elif(imc < 30):
    print('Sobrepeso')
elif(imc < 35):
    print('Obesidade grau I')
elif(imc < 40):
    print('Obesidade grau II')
else:
    print('Obesidade grau III')