def square(number):
    answer = number*number
    print(answer)

def add(x,y):
    answer = x+y
    return answer

def multiply(a,b):
    answer = a*b
    return answer

def divide(c,d):
    answer = c/d
    return answer

def subtract(e,f):
    answer = e-f
    return answer

def exponent(g):
    answer = g**2
    return answer

def modulus(h):
    answer = h%2
    return answer


def sum (* numbers):
    total = 0
    for number in numbers:
        total+=number
    return total
   


fruits = ["mango", "banana", "apples"]
for fruit in fruits:
    print (fruit)