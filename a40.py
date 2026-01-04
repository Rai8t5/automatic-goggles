def flipfloop(number1, number2):
    flips = 0
    while(number1 > 0 or number2 > 0):
        t1 = (number1 & 1)
        t2 = (number2 & 1)
        if(t1 != t2):
            flips += 1

        number1>>=1
        number2>>=1
    
    return flips

number1 = int(input("enter frst number:"))
number2 = int(input("enter second number:"))
print("\nNumber of flips needed :",flipfloop(number1, number2))