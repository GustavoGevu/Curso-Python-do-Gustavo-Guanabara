print('='*30)
print('10 termos de uma PA')
print('='*30)
primeiro = int(input('Primeiro Termo: '))
razao = int(input('Razão: '))
decimo = primeiro + (10-1) * razao

for i in range(primeiro,decimo + razao,razao):
    print(f'{i} -->', end=" ")
print('Acabou')