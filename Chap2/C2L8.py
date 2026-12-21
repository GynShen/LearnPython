# Assignment
# Fix the bug on line 7. Use an f-string to inject the dynamic values into the string:

# Replace NAME with the value of the name variable

# Replace RACE with the value of the race variable

# Replace AGE with the value of the age variable

name = "Yarl"
age = 37
race = "dwarf"

# Don't edit above this line
sentence = f"{name} is a {race} who is {age} years old."
print(sentence)

#OR
print(f"{name} is a {race} who is {age} years old.")