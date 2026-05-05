x= 1

while x <= 3:
    print(x,"indiozinhos")
    x += 1

lista= ["Dom", "Seg", "Ter", "Quar", "Quin", "Sex", "Sab"]
for dia in lista:
    print(dia)

nome= "Eduardo"
for letra in nome:
    print(letra)

# for i in  range(7):
#     print(f"{i+1}. {lista[i]}")
#     for j in range(5):
#         print("j")


for i in  range(7):
    print(f"{i+1}. {lista[i][0]}")