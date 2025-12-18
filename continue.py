# Continue - Usado para pular a iteração atual de um loop e continuar com a próxima iteração.
# O comando 'continue' é utilizado dentro de loops para pular o restante do código na iteração atual e passar para a próxima iteração do loop.

# Exemplo 1: Pular números ímpares de 1 a 100
for numero in range(1, 101):
    if numero % 2 == 0: # Uma forma de verificar se o número é par, é ver se o resto da divisão por 2 é igual a 0
        print(numero)
    else:
        continue