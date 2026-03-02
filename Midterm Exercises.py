def force_multiple_of_six():
    """
    Force the user to provide an integer that is a multiple of six
    :param: None
    :return: the valid integer entered by the user
    """
    while True:
        # Prompt user for input (Session 3&4, Page 56)
        user_input = input("Please enter a multiple of 6: ")

        try:
            # Convert string input to integer (Session 3&4, Page 56)
            number = int(user_input)

            # Check if divisible by 6 using modulo (Session 5&6, Page 6)
            if number % 6 == 0:
                return number
            else:
                print("That is not a multiple of 6. Please try again.")

        except:
            # Catch non-integer inputs as seen in Midterm Prep (Session 11&12, Page 3)
            print("Invalid input! Please enter a whole number.")
result = force_multiple_of_six()
print("The final number is:", result)