import requests

try:
    url = input("Enter the url")
    response = requests.get(url=url)
    print(response.status_code)
except requests.exceptions.ConnectionError:
    print("Exception due to connection error")
except requests.exceptions.Timeout:
    print("Exception due to connection error")
except Exception as e:
    print(e)


def vwo_login(user):
    if user!= "admin":
        raise Exception("You are not admin, not auth.")
    return "Welcome Admin"

# print(vwo_login("pramod"))
print(vwo_login("admin"))


# Create a Class for the Custom Exception

class InvalidAgeException(Exception):
    pass

def can_you_drink(age):
    if age < 18:
        raise InvalidAgeException("You can't drink!")
    else:
        print("You can drink!")

# can_you_drink(17)
can_you_drink(25)


#FIle reading exception handling

try:
    data = open("09_Exceptions/test.json").read()
    print(data)
except FileNotFoundError as fnf:
    print(fnf)