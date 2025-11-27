def isEvenorOdd(n):
    if(n^1==n+1):
        return True
    else:
        return False

number=int(input("Please enter a number to be checked: "))
if isEvenorOdd(number):
    print(number," is an even number.")
else:
    print(number," is an odd number.")