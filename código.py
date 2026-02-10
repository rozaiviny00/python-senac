
num=int(input("que numero deseja?:"))
if num in range (1,100):
     if num %3==0 and num %5==0:
        print("frizzbuzz")
     if num %3==0:
        print("frizz")
     if num %5==0:
        print("buzz")
else:
        print(num)



