def adding1(n):
    if (n&1) != 1:
        n = (n|1)
        print(n)

    else:
        n = (n|2)
        print(n)

n = int(input("Enter a value for n: "))
adding1(n)