fruta = ['maça', 'banana', 'laranja', 'pitaya', 'mamão']
print(f'Todas as frutas ===> {fruta}')
print(f'Todas as frutas ===>{fruta[4]}')
tamanho = len(fruta)
print (f'O tamanho da lista é {tamanho}')
print('--------')
fruta[1] = 'uva'
print (f'Todas as frutas ===> {fruta}')
fruta.insert(2,'abacaxi')
print(f'Lista atualizada ===> {fruta}')
tamanho2=len(fruta)
print (f'O tamanho da lista é {tamanho2}')