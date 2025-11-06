def fibb(n):
    if n<=0:
        return "Invalid Input"
    elif n==1:
        return 0
    elif n==2:
        return 1
    else:
        return fibb(n-1) + fibb(n-2)
    
num = int(input("Enter Number: "))
print(fibb(num))