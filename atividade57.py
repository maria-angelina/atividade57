# Leia idades de várias pessoas até que o usuário digite -1.
# Calcule a média das idades somente dos maiores de 18 anos.
# Se não houver maiores de idade, exiba mensagem apropriada.

soma= 0
cont = 0
while True:
    idade= int(input("idade: "))
    if idade == -1:
        break
    if idade > 18:
        soma += idade 
        cont += 1

if cont > 0:
    print("media dos maiores de 18:", soma/ cont)
else:
    print("nenhum maior de 18 foi informado")