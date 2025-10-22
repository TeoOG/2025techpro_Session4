import math

def checkprime(number):
    if number <= 1:
            return False
    for i in range(2, int(math.sqrt(number))+1):
            if number % i == 0:
                        return False
    return True

my_input = int(input("Give number to check for prime factors "))

temp = my_input

while not checkprime(temp):
    for i in range(2, temp):
        if temp % i == 0:
                print("Prime factor:", i)
                temp = temp // i
                break

print("Prime factor: ", temp)