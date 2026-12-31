def fizz_buzz(input):
    if input % 3 == 0 and input % 5 == 0:
        print("Fizz Buzz")
    elif input % 5 == 0:
        print("Buzz")
    elif input % 3 == 0:
        print("Fizz ")
    else:
        print("Fizz Buzz")


fizz_buzz(input=67)
