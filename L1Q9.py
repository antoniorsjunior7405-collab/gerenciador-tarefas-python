# Solicite um valor em reais e imprima o equivalente em dólares (considere a cotação fixa). 

real= float(input("Digite um valor em reais: "))

cotacao= 5.25

dolares= real/cotacao

print(f"Esse é o valor convertido em dólares: {dolares:.2f}")