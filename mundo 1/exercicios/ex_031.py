km = int(input('Digite quantos Km pretende rodar na viagem: '))
if(km <= 0):
    print('erro !')
elif(km <= 200):
    print(f'O preço a pagar na viagem vai ser de {km*0.5}')
elif(km > 200):
    print(f'O preço a pagar na viagem vai ser de {km*0.45}')
