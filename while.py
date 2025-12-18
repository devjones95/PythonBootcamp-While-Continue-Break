# Loop While
# While nada mais é do que uma estrutura de repetição que executa um bloco de código enquanto uma condição for verdadeira.

# Exemplo 1: Contagem de 1 a 5
tentativas = 0
while tentativas < 5: # Enquanto tentativas for menor que 5
    print(f'Tentativa n° {tentativas}, tente novamente')
    tentativas += 1
    
# Exemplo 2: Validação de senha
senha = ''
while senha != '12345':
    senha = input('Digite a senha para entrar: ')
print('Senha correta! Bem vindo!')

# Exemplo 3: Ir ver o por do sol ás 17h
horario = 0
while horario <= 17:
    print(horario)
    horario += 1
print('Hora de ver o por do sol!')

# Exemplo 4: Contagem regressiva
contador = 10
while contador >= 0:
    print(contador)
    contador -= 1