def numofbits(n):
    count=0

    while(n):
        count+=1
        n>>=1
    return count
number=int(input("Please enter a number to count bits: "))  
print("Number of bits ",numofbits(number))