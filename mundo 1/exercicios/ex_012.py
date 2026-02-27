preco = float(input('Digite o valor total do produto: '))
desconto = float(input('Digite o desconto do produto: '))
print(f'O produto custa {preco}\nTem desconto de {desconto}\n o total pago é {preco*(1.00-(desconto/100))}')
