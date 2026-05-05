# Solicite o valor do lado de um quadrado e imprima sua área. 


lado= float(input("Digite o valor do lado de um quadrado:"))

if lado < 0:
    print("Valor inválido!")
else:
    area = lado ** 2
    print("Área: ", area)
