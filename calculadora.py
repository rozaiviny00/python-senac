
def soma(x,y):
    r=x+y
    return r
def  subtracao(x,y):
    r=x-y
    return r
def divisao(x,y):
    r=x/y
    return r
def multiplicacao(x,y):
    r=x*y
    return r
operacao=input("qual operacao deseja:")
x=int (input("digite o valor da operacao x:"))
y=int (input("digite o valor da operacao y:"))
if operacao=="soma":
    somar =soma(x,y)
    print(somar)
if operacao=="subtracao":
    subt =subtracao(x,y)
    print(subt) 
if operacao=="multiplicacao":
    mult =multiplicacao(x,y)
    print(mult) 
if operacao=="divisao":
    div =divisao(x,y)
    print(div) 