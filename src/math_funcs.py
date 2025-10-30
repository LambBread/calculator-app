
def add(x, y):
    return x + y
def subt(x, y):
    return x - y
def mult(x, y):
    return x * y
def div(x, y):
    if y == 0:
        # raise error if divide by zero
        raise ValueError("Division by zero is not defined")
    else:
        return x / y
def custom_pow(x, y):
    # truncate to int
    result = 1
    try:
        new_y = int(y)
        new_x = float(x)
    except ValueError:
        print("Error in custom_pow: cannot convert this string to int")
    
    if new_y < 0:
        new_y *= -1 # flip to positive
        return div(1, custom_pow(new_x, new_y)) # return 1 divided by custom_pow
    
    # multiply new_y times
    for i in range(new_y):
        result *= new_x
    return result
# tetration (repeated exponents)
def custom_tetr(x, y):
    try:
        new_y = int(y)
        new_x = int(x)
    except ValueError:
        print("Error in custom_tetr: cannot convert this string to int")

    if new_y < 0:
        raise ValueError("Negative tetration is too complicated") # lol
    if new_y == 0:
        return 1
    #result = new_y
    result = new_x
    for i in range(new_y):
        result = custom_pow(result, new_y)
        #print(f"Doing {new_x}^{result}")
        #result = custom_pow(new_x, result)
    return result
# convert number to roman numeral
def to_roman(x):
    result = ""
    # dict containing translated values
    roman_dict = {
        1000: "M",
        900: "CM",
        500: "D",
        400: "CD",
        100: "C",
        90: "XC",
        50: "L",
        40: "XL",
        10: "X",
        9: "IX",
        5: "V",
        4: "IV",
        1: "I"
    }
    try:
        new_x = int(x) + 1
        # convert by going through dict and adding
        for key, value in roman_dict.items():
            while new_x > key:
                result += value
                new_x -= key
        return result
    # invalid input
    except ValueError:
        print("Error in to_roman: cannot convert this string to int")
# convert roman numeral to normal number
def to_normal(roman):
    #first attempt
    """
    result = 0
    #conversion dict
    roman_dict = {
        "M": 1000,
        "D": 500,
        "C": 100,
        "L": 50,
        "X": 10,
        "V": 5,
        "I": 1
    }

    # get the index of a character in the keys of a dict
    def index_of_dict(character):
        return list(roman_dict.keys()).index(character)
    try:
        # loop until second-last element
        for i in range(len(roman) - 1):
            if roman[i].upper() in roman_dict:
                # if things like IV, XC, etc. add V - I or C - X for example
                if index_of_dict(roman[i].upper()) < index_of_dict(roman[i + 1].upper()):
                    result += roman_dict[roman[i].upper()] - roman_dict[roman[i + 1]] 
                else:
                    result += roman_dict[roman[i].upper()]
            else:
                #invalid roman numeral
                raise KeyError("not in dict")
        #handle last element
        result += roman_dict[roman[-1].upper()]
        return result
    except KeyError:
        print("Error in to_normal: not valid roman numeral")
    """
    #attempt 2
    """
    roman_dict = {
        "I": 1,
        "V": 5,
        "X": 10,
        "L": 50,
        "C": 100,
        "D": 500,
        "M": 1000
    }
    total = 0
    prev_value = 0
    try:
        for c in reversed(roman):
            current_val = roman_dict[c]
            print(total)
            if current_val >= prev_value:
                total += current_val
            else:
                total += current_val
            prev_val = current_val
    except KeyError:
        print("Error in to_normal: invalid roman numeral")
    return total
    """
    romanDict = {
        "M": 1000,
        "D": 500,
        "C": 100,
        "L": 50,
        "X": 10,
        "V": 5,
        "I": 1
    }
    res = 0
    i = 0
    try:
        while i < len(roman):
            # handle things like IV
            if i + 1 < len(roman) and romanDict[roman[i]] < romanDict[roman[i+1]]:
                res += romanDict[roman[i+1]] - romanDict[roman[i]]
                #skip next symbol
                i += 1
            else:
                # add value from dict otherwise
                res += romanDict[roman[i]]
            i += 1
        return res
    except KeyError:
        print("Error in to_normal: invalid roman numeral")
