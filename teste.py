idade=int(input("qual sua idade:"))
if idade>=18 and idade<60:
    print("pode dirigir")
else:
    if idade >=60 :
        print("fazer prova")  
        nota=int(input("qual sua nota:"))
        if  nota>=6:
            print("pode dirigir")
        else:
            print("não pode dirigir")