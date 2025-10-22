
import math



def checkprime(number):
        if number <= 1:
                return False
        for i in range(2, int(math.sqrt(number))+1):
                if number % i == 0:
                        return False
        return True
        
def nextprime(n):
        cand = n + 1
        while not checkprime(cand):
                cand = cand + 1
        return cand




number = int(input("give number to check if prime "))
# i = 2 

checkprime(number)

if checkprime(number):
        print("Is Prime!")
else:
        print("Not Prime!")


nextprime(number)
print("Next prime is:", nextprime(number))



