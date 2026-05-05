# Solicite a altura e o peso do usuário. Calcule o IMC
# (Índice de Massa Corporal) e imprima o resultado. 

peso= float(input("Digite seu peso: "))
altura= float(input("Digite sua altura: "))

imc= peso/(altura**2)

print("Esse é o seu imc: ", imc)