notas=[6,5,4,9,7,8,10]
soma=0
for nota in notas:
    soma+=nota
media=soma/len(notas)
contador= 0
for nota in  notas:
    if nota >=media:
         contador+=1
print(contador)
