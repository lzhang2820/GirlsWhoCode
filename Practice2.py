
"""""
def greet_user (name):
    print("Hello," + name + "! Welcome to Girls who Code.")
# calling the function through user input
name = input("What is your name?")
greet_user(name)

#call the function
greet_user ("Lou")
greet_user ("Maia")


"""""
"""""
# create a function that adds two numbers and returns the results
def add_number(a,b):
    print (a+b)


# call the function
add_number (25, 45)

def add_number(a,b):
    total= a + b
    return total

result = add_number (10,20)
print("Returned result:", result)
"""""

# Use if Statements to Print a Message based on Age
def age_message (age):
    if age <13:
        print ("You are a child.")
    elif age <18:
        print ("You are a teenager.")
    else:
        print("You are an adult.")

# Call the function with different ages
age_message (10)
age_message (15)
age_message (20)

# You can combine this with input() to make it interactive
user_age = int(input("Enter your age:"))
age_message (user_age)
