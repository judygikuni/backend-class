fruits = ["mango", "banana", "apples"]
for fruit in fruits:
    print (fruit)


my_tuple = (1,2,3,6,7)
for x in my_tuple:
    print(x+1)


def greet(name):
    print("Hello" + " "+name)

greet("Judy")

def add(x,y):
    print(x+y)

add(4,6)


def check_num(number):
    for numb in number:
        if numb%2==0:
            print (f"{numb} is even")
        else:
            print (f"{numb} is odd")

    # return numb
       

check_num([2,4,6,7,9,10])


# Write a Python program to sum all the items in a list

def sum_num(numbers):
    x = 0
    for n in numbers:
        x +=n
    return x

print(sum_num([2,4,5,8]))

def product_num(number):
    y = 1
    for m in number:
        y*=m
    return y

print(product_num([4,5,7,8]))


def hello_students(*students):
    for student in students:
        print(f"Hello {student}")

hello_students("Jane", "Judy", "Hannah")

def welcome_student(**kwargs):
    print(kwargs)


welcome_student(name = "Judy", age= 40, country= "Kenya")

# Maximum Number
def max_num(x,y,z):
    return max(x,y,z)

print(max_num(10,25,80))

def maximum_number(a,b,c):
    if a >= b and a >=c:
        return a
    elif b>=c and b>=a:
        return b
    else:
        return c
    
print(maximum_number(5,50,80))


#Reverse a string

def reverse_string(word):
    return word[::-1]

print(reverse_string("father"))


def check_range(i):
        if i in range(7,14):
            return "Number in range"
        else:
            return "Number not in range"
        
print(check_range(10))





# Sum of numbers

def sum_num(*numbers):
    sum = 0
    for n in numbers:
        sum+=n
    return sum
    

print(sum_num(3,6,7,9,10))

# Sum of only positive numbers

def sum_positive(*number):
    sum = 0
    for x in number:
        if x > 1:
            sum += x
    return sum 

print(sum_positive(-4,-6,7,6,9)) 


# sum of all numbers divisible by 3

def sum_divisible(*number):
    sum = 0
    for n in number:
        if n%3 != 0:
            sum +=n
    return sum
    
print(sum_divisible(3,9,6,7,2))


# Write a Python program to find the sum of numbers in a nested list.

def sum_nested(number):
    sum = 0 
    for s in number:
        for x in s:
            sum +=x
    return sum 

print(sum_nested([[1,2,3],[1,2,3]]))


# Write a Python program to find the sum of the digits of each element in a list.

def sum_digits(digit):
    # create an empty list
    result = []           
    for x in digit:
        sum = 0
        for l in str(x):
            # change the digit into a string
            sum+= int(l)
            # bring it back to an integer
        result.append(sum)
    return result

print(sum_digits([123,67,99,10]))

# MULTIPLACATION

# Write a Python program to multiply all the items in a list


def num_multiply(*nums):
    multiple = 1
    for num in nums:
        multiple*=num
    return multiple

print (num_multiply(4,6,7))

# Write a Python program to find the product of only the odd numbers in a list.

def odd_multiple(*digits):
    multi = 1
    for x in digits:
        if x %2 != 0:
            multi*=x
    return multi

print(odd_multiple(8,9,10))


# Write a Python program to multiply all elements in a list except those that are zero.

def zero_num(*number):
    num =1
    for n in number:
        if n !=0:
            num*=n
    return num

print (zero_num(3,4,5,7,0))

# Write a Python program to find the product of numbers in a list without using a loop.

import math
def product_num(*digits):
    x = math.prod(digits)
    return x

print(product_num(4,6,8,9))

# Write a Python program to calculate the cumulative product of elements in a list.

def cumulative_product(*input_list):
    cumulative = 1
    result = []
    for num in input_list:
        cumulative *=num
        result.append(cumulative)
    return result

print(cumulative_product(38,10,20))


# Write a Python program to get the largest number from a list.





recipes = []      	# global list
def add_recipe(title, ingredients, steps):
    recipes.append({
        "title": title,
        "ingredients": ingredients,
        "steps": steps
    })
def search_recipes(query):
    words = query.lower().split()
    print(words)
    result = []
    for r in recipes:
        title = r["title"].lower()
        ing  = [i.lower() for i in r["ingredients"]]
        if all(any(w in field for field in [title, *ing]) for w in words):
            result.append(r)
    return result
# --- demo ---
add_recipe("Chapati", ["Flour", "Water", "Oil"], ["Mix", "Roll", "Fry"])
add_recipe("Fruit Salad", ["Mango", "Banana"], ["Chop", "Serve"])
print(search_recipes("chapati")) 	# Chapati
print(search_recipes("mango")) 	# Fruit Salad


    