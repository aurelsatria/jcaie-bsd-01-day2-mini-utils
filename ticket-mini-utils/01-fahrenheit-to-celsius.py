# input
temperatureFehrenhait: int = int(input("Input Fahrenhait Temperature: "))


# logic and return output
def fahrenheit_to_celsius(fahrenhait):
    celcius = int((fahrenhait - 32) * 5 / 9)

    print(celcius)

    return celcius


# call function
fahrenheit_to_celsius(fahrenhait=temperatureFehrenhait)
