palavra=(input("escolha uma palavra:"))
vogal= "aeiouAEIOU"
contador_vogal= 0
for letra in palavra:
    if letra in vogal:
        contador_vogal+=1
print(contador_vogal)




