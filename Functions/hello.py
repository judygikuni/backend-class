def hello():
    print("Hello AkiraChix")

# hello()

def say_hello(name):
    print(f"Hello {name}")


def hello_student(name, age):
    year = 2025 - age
    print(f"Hello {name}, born in {year}")

def my_country(name = "Uganda"):
    print(f"I love my country {name}")


def hello_students(*students):
    for student in students:
        print(f"Hello {student}")

# def welcome_student(**kwarys):
#     print(kwarys)


def welcome_student(**kwarys):
    name = kwarys.get("name", "Stranger")
    age = kwarys.get("age", "Undefined")
    country = kwarys.get("country", "Unknown Country")
    print(f"Hello {name} from {country}, your age is {age}")


def stats(*args, **kwargs):
    print(args)
    print(kwargs)