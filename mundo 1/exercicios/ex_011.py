largura = float(input('Digite a largura da parede: '))
altura = float(input('Digite a altura da parede: '))
quantas_demao = float(input('Digite demão vai fazer: '))
area = largura* altura
demao = area/2
print(f'Sua parede tem dimensão de {largura}x{altura} e sua area é de {area:.2f}m².\nPara pintar essa parede pecisa de {(demao*quantas_demao):.2f}L de tinta')
