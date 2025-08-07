fruta = ['maça', 'banana', 'uva']
print(f'Todas as frutas ===>{fruta}')
tamanho = len(fruta)
print (f'/o tamanho da lista é {tamanho}')
print('------')
fruta.pop(2)
print(f'A nova lista é {fruta}')


fruta.remove('laranja')
print(f'todas as frutas==>{fruta}')
fruta.pop(1)
print(fruta)
frutanova = fruta.copy
frutanova.append('melancia')
print(f'lista de frutas {fruta}')
print(f'lista de frutas novas {frutanova}')