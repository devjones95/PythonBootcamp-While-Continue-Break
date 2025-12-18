# Break é usado para sair de loops antecipadamente
# Como por exemplo, em um loop while ou for

# Exemplo 1: Usando break em um loop while
for numero in range(100):
    if numero == 50:
        print('Número 50 encontrado. Finalizando o loop.')
        break
    print(numero)
print('Loop finalizado.')


# Exemplo 2: Usando o break em uma lista
frutas = ['maçã', 'banana', 'laranja', 'abacaxi', 'uva']
for fruta in frutas:
    if fruta == 'banana': # não queremos que banana seja adicionada na dieta
        continue
    print(f'{fruta} foi adicionada na dieta.' )
    
