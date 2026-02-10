"""
5-6. Stages of Life: Write an if-elif-else chain that determines a person’s stage of life. Set a value for the variable age, and then:

If the person is less than 2 years old, print a message that the person is a baby.
If the person is at least 2 years old but less than 4, print a message that the person is a toddler.
If the person is at least 4 years old but less than 13, print a message that the person is a kid.
If the person is at least 13 years old but less than 20, print a message that the person is a teenager.
If the person is at least 20 years old but less than 65, print a message that the person is an adult.
If the person is age 65 or older, print a message that the person is an elder.
"""
print("Please enter your age:")
user_age: int = int(input())

if(user_age < 2):
    print("You are a baby")
elif(user_age >= 2 and user_age < 4):
    print("You are a toddler")
elif(user_age >= 4 and user_age < 13):
    print("You are a kid")
elif(user_age >= 13 and user_age < 20):
    print("You are a teenager")
elif(user_age >= 20 and user_age < 65):
    print("You are an adult")
else:
    print("You are an elder")