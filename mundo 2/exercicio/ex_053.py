frase = str(input('Digite uma frase: ')).strip().upper()
frase_limpa = frase.replace(' ', '')
inverso = frase_limpa[::-1]

if (frase_limpa == inverso):
    print('é um palindrome')
else:
    print('não é um palindrome')
