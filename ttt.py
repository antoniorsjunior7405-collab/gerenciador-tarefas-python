num= int(input("Digite um número: "))

if num % 2 == 0:
    print("Esse número é par!")
else:
    print("Esse número é ímpar!")


num1= int(input("Digite um número: "))
num2= int(input("Digite outro número: "))

if num1 > num2:
    print(num1, "é maior")
else:
    print(num2, "é maior")


aluno= input("Digite o nome do aluno: ")
nota= int(input("Digite a nota do aluno"))

if nota >= 6:
    print(aluno, "foi aprovado!")
else:
    print(aluno, "Reprovado")

idade= int(input("Digite sua idade: "))

if idade <= 12:
    print("Criança")
if idade >= 13 or idade <= 17:
    print("Adolescente")

