#criando lista com entrada do usuário
fruta = []

for i in range(3):  #um vetor com tamanho de 3
    x = input(f'Digite o nome da {i+1}ª fruta')
    fruta.append(x)
print(f'Lista de frutas {fruta}')