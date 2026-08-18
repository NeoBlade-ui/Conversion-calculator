# Dictionaries

# Distance dict
distance_dict = {
    "millimeter": 1000000,
    "millimeters": 1000000,
    "mm": 1000000,
    "cm": 100000,
    "centimeter": 100000,
    "centimeters": 100000,
    "meter":  1000,
    "meters":  1000,
    "m": 1000,
    "kilometer": 1,
    "kilometers": 1,
    "km": 1
}

# Time dict
time_dict = {
    "ms": 31557600000,
    "millisecond": 31557600000,
    "milliseconds": 31557600000,
    "s": 31557600,
    "second": 31557600,
    "seconds": 31557600,
    "m": 525600,
    "minute": 525600,
    "minutes": 525600,
    "h": 8760,
    "hour": 8760,
    "hours": 8760,
    "d": 365.25,
    "day": 365.25,
    "days": 365.25,
    "w": 52,
    "week": 52,
    "weeks": 52,
    "y": 1,
    "year": 1,
    "years": 1
}

# Weight dict
weight_dict = {
    "milligram": 1000000000,
    "milligrams": 1000000000,
    "mg": 1000000000,
    "gram": 1000000,
    "grams": 1000000,
    "g": 1000000,
    "kilogram": 1000,
    "kilograms": 1000,
    "kg": 1000,
    "tonne":1,
    "tonnes": 1,
    "t": 1
}

# Volume dict
volume_dict = {
    "milliliter": 1000000,
    "milliliters": 1000000,
    "ml": 1000000,
    "liter": 1000,
    "liters": 1000,
    "l": 1000,
    "kiloliter":1,
    "kiloliters":1,
    "kl":1,
    "megalitre":0.001,
    "megalitres":0.001,
    "ML":0.001,
}

# Functions go here
def statement_generator(statement, decoration):
    print(f"\n{decoration * 5} {statement} {decoration * 5}")

# Displays instructions
def instructions():
    statement_generator("The Ultimate Conversion Calculator Instructions", "-")

    print('''
- Choose what dictionary to use (Distance, Time, Weight, Volume)
- Input amount
- Input Unit to be converted from 
- Input Unit to be converted to
- At any time type "xxx" to reset (except How much?)
- Available Units:
- Distance: millimeter (mm), centimeter (cm), meter (m), kilometer (km)
- Time: millisecond (ms), second (s), minute (m), hour (h), day (d), week (w), year (y)
- Weight: milligram (mg), gram (g), kilogram (kg), tonne (t)
- Volume: milliliter (ml), liter (l), kiloliter (kl), megalitre(ML)
''')

def num_check(question):

    error = "Please enter a number that is more then 0\n"
    while True:

        response = input(question).lower()
        if response == "xxx":
            return response

        try:
            # ask the user for a number
            response = float(response)

            # check that the number is between 1 and 200
            if response > 0:
                return response
            else:
                print(error)

        except ValueError:
            print(error)

def unit_check(question):

    error = "Please enter a valid unit\n"
    while True:

        try:
            # ask the user for a unit
            response = str(input(question))

            # check that the unit is valid
            if response in distance_dict or time_dict or weight_dict or volume_dict:
                return response
            else:
                print(error)

        except ValueError:
            print(error)

def dict_check(question):

    error = "Please enter a valid calculator\n"
    while True:

        try:
            # ask the user for a number
            response = str(input(question))

            # check that the number is more than zero
            if response == "distance" or "time" or "weight" or "volume":
                return response
            else:
                print(error)

        except ValueError:
            print(error)

# Display instructions if requested
want_instructions = input("Press enter to view instructions or any other key to not ")

# Display instructions if requested
if want_instructions == "":
    instructions()

# Main routine
to_unit =0
from_unit =0
amount = 0

dictionary = input("\nPlease choose what calculator to use ")

while True:
    # Calculators

    if dictionary == "distance":
        # Get amount and units
        while True:
            amount = num_check("How much? ")
            if amount == "xxx":
                break
            elif amount >0:

                while True:
                    from_unit = unit_check("From Unit? ")
                    if from_unit == "xxx":
                        break
                    elif from_unit in distance_dict:

                        while True:
                            to_unit = unit_check("To Unit? " )
                            if to_unit == "xxx":
                                break
                            elif to_unit  in distance_dict:

                                # Multiply to get standard value
                                multiply_by = distance_dict[to_unit]
                                standard = amount * multiply_by
                                # Divide to get to desired value
                                divide_by = distance_dict[from_unit]
                                answer = standard / divide_by
                                print(f"there are {amount} {from_unit} in {answer} {to_unit}")

                            break

                    else:
                        print("Please enter a valid unit")
                    break

    elif dictionary == "time":
        # Get amount and units
        while True:
            amount = num_check("How much? ")
            if amount == "xxx":
                break
            if amount > 0:

                while True:
                    from_unit = unit_check("From Unit? ")
                    if from_unit =="xxx":
                        break
                    elif from_unit in time_dict:

                        while True:
                            to_unit = unit_check("To Unit? ")
                            if to_unit =="xxx":
                                break
                            elif to_unit in time_dict:
                                # Multiply to get standard value
                                multiply_by = time_dict[to_unit]
                                standard = amount * multiply_by
                                # Divide to get to desired value
                                divide_by = time_dict[from_unit]
                                answer = standard / divide_by
                                print(f"there are {amount} {from_unit} in {answer} {to_unit}")

                            break

                    else:
                        print("Please enter a valid unit")
                    break

    elif dictionary == "weight":
        # Get amount and units
        while True:
            amount = num_check("How much? ")
            if amount == "xxx":
                break
            if amount > 0:

                while True:
                    from_unit = unit_check("From Unit? ")
                    if from_unit == "xxx":
                        break
                    elif from_unit in weight_dict:

                        while True:
                            to_unit = unit_check("To Unit? ")
                            if to_unit == "xxx":
                                break
                            elif to_unit in weight_dict:
                                # Multiply to get standard value
                                multiply_by = weight_dict[to_unit]
                                standard = amount * multiply_by
                                # Divide to get to desired value
                                divide_by = weight_dict[from_unit]
                                answer = standard / divide_by
                                print(f"there are {amount} {from_unit} in {answer} {to_unit}")

                            break

                    else:
                        print("Please enter a valid unit")
                    break

    elif dictionary == "volume":
        # Get amount and units
        while True:
            amount = num_check("How much? ")
            if amount == "xxx":
                break
            if amount > 0:

                while True:
                    from_unit = unit_check("From Unit? ")
                    if from_unit == "xxx":
                        break
                    elif from_unit in volume_dict:

                        while True:
                            to_unit = unit_check("To Unit? ")
                            if to_unit == "xxx":
                                break
                            elif to_unit in volume_dict:
                                # Multiply to get standard value
                                multiply_by = volume_dict[to_unit]
                                standard = amount * multiply_by
                                # Divide to get to desired value
                                divide_by = volume_dict[from_unit]
                                answer = standard / divide_by
                                print(f"there are {amount} {from_unit} in {answer} {to_unit}")

                            break

                    else:
                        print("Please enter a valid unit")
                    break

    elif dictionary == "xxx":
        break

    else:
        print(f"\n{dictionary} is not valid please enter a valid calculator")

    if from_unit == "xxx":
        print(" You entered 'xxx'")
        break

    elif to_unit == "xxx":
        print(" You entered 'xxx'")
        break

    elif amount == "xxx":
        print(" You entered 'xxx'")
        break

    else:
        dictionary = input("\nPlease choose what calculator to use ")
