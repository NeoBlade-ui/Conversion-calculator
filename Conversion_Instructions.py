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

# Display instructions if requested
want_instructions = input("Press enter to view instructions or any other key to not ")

# Display instructions if requested
if want_instructions == "":
    instructions()