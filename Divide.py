def divide(ourDividend,ourDivisor):
    sign = (-1 if((ourDividend < 0) ^
                  (ourDivisor < 0)) else 1)

    ourDividend = abs(ourDividend)
    ourDivisor = abs(ourDivisor)

    qoutientNumber = 0
    tempNumber = 0

    for i in range(31, -1, -1):
        if (tempNumber + (ourDivisor << i) <= ourDividend):
            tempNumber += ourDivisor << i
            qoutientNumber |= 1 << i

    if sign == -1:
        qoutientNumber = -qoutientNumber
    return qoutientNumber
    
a = int(input("Enter value for a in a/b: "))
b = int(input("Enter value for b in a/b: "))

print("Result of ",a,"/",b,"is", divide(a,b))