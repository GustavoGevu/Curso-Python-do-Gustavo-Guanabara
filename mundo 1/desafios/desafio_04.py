valor = input('Digite algo: ')
print(valor.isalnum()) # Retorna True se todos os caracteres forem alfanuméricos (letras ou números)
print(valor.isalpha()) # Retorna True se todos os caracteres forem letras (do alfabeto)
print(valor.isascii()) # Retorna True se todos os caracteres forem do padrão ASCII (sem acentos ou emojis complexos)
print(valor.isdecimal()) # Retorna True se todos os caracteres forem dígitos decimais (0-9)
print(valor.isdigit()) # Retorna True se for dígito (inclui subscritos e sobrescritos como ² ou ³)
print(valor.isidentifier()) # Retorna True se a string for um nome de identificador/variável válido em Python
print(valor.islower()) # Retorna True se todos os caracteres alfabéticos estiverem em minúsculo
print(valor.isnumeric()) # Retorna True se for numérico (inclui frações como ½ e algarismos romanos em alguns contextos)
print(valor.isprintable()) # Retorna True se todos os caracteres puderem ser impressos (não inclui caracteres de controle como \n)
print(valor.isspace()) # Retorna True se a string contiver apenas espaços em branco (inclui tabs e quebras de linha)
print(valor.istitle()) # Retorna True se a string estiver no formato de título (Cada Palavra Com Inicial Maiúscula)
print(valor.isupper()) # Retorna True se todos os caracteres alfabéticos estiverem em maiúsculo