
numeros= [0,1,0,1,0]
qtd_impar= []

for numero in numeros:
    if numeros.count(numero)% 2 == 1 and numero not in qtd_impar:
          qtd_impar.append(numero) 

print(qtd_impar)


    