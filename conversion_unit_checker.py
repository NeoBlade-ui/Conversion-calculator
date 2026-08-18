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

# volume dict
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

while True:
    from_unit = unit_check("From Unit? ")
    if from_unit == "xxx":
        break
    elif from_unit in time_dict:
        print("unit accepted")
    elif from_unit in distance_dict:
        print("unit accepted")
    elif from_unit in volume_dict:
        print("unit accepted")
    elif from_unit in weight_dict:
        print("unit accepted")
    elif from_unit not in weight_dict or distance_dict or volume_dict or time_dict:
        print("Please enter a valid unit")
