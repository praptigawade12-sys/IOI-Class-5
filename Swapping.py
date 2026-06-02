def swap1(a,b):
    a = a^b
    b = a^b
    a = a^b

    print("After Swapping : a =",a,", b =",b)

def swap2(a,b):
    a = (a & b) + (a | b)
    b = a + (~b) + 1
    a = a + (~b) + 1

    print("After Swapping : a =",a,", b =",b)

a = int(input("Enter value for a :"))
b = int(input("Enter value for b :"))
swap1(a,b)
swap2(a,b)