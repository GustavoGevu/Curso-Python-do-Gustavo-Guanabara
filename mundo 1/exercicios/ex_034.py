import time
salario = int(input('Digite seu salario: '))
print('='*30)
print('Procesando...')
print('='*30)
time.sleep(3)
if(salario > 1250):
    print('='*30)
    print('Voce teve um aumento de 10% no seu salario')
    print(f'seu salario atual: {salario}$')
    print(f'seu novo salario: {salario*1.10:.2f}$')
    print('='*30)
elif(salario <= 1250):
    print('='*30)
    print('Voce teve um aumento de 15% no seu salario')
    print(f'seu salario atual: {salario}$')
    print(f'seu novo salario: {salario*1.15:.2f}$')
    print('='*30)

