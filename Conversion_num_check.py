def num_check(question):

    error = "Please enter a number more than zero\n"
    while True:

        try:
            # ask the user for a number
            response = float(input(question))

            # check that the number is more than zero
            if response > 0:
                return response
            else:
                print(error)

        except ValueError:
            print(error)
# Get amount and units
while True:
    amount = num_check("How much? ")
    if amount > 0:
        continue
