'''
Desafio 1:
Crie um loop while que irá contar e imprimir no console de 1 até 120.
'''
contador = 1
while contador <= 120:
    print(contador)
    contador += 1
    

'''
Desafio 2:
Crie um loop while que irá continuamente pedir ao usuário a senha para entrada, e só irá permitir o progrma continuar caso ele sigite a senha 'secreto'
'''
senha = ''
while senha != 'secreto':
    senha = input('Digite a senha: ')
print('Senha correta! Acesso permitido.')

'''
Desafio 3:
Crie um loop que conte e imprima na tela o valor em ordem decrescente de 100 a 1.
'''
contador = 100
while contador >= 1:
    print(contador)
    contador -= 1
    

'''
Desafio 4:
Use a operação necessária (break ou continue) para que a seguinte condição aconteça:
- Ao chegar no estilo "Pop", o mesmo não deve ser impresso na tela.
'''
estilos_musicais = ['Rock', 'Jazz', 'Pop', 'Classical', 'Hip-Hop']
for estilo in estilos_musicais:
    if estilo == 'Pop':
        continue
    print(estilo)
    
    
'''
Desafio 5:
Use a operação necessária (break ou continue) para que a seguinte condição aconteça:
- Ao chegar ao estilo 'Classical', a execução do loop deve ser interrompida.
'''
estilos_musicais = ['Rock', 'Jazz', 'Pop', 'Classical', 'Hip-Hop']
for estilo in estilos_musicais:
    if estilo == 'Classical':
        break
    print(estilo)