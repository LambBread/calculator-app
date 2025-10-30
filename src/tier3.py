import math_funcs
def roman_calc():
    running = True
    # until user asks to stop
    while running:
        # until valid input
        internal_running = True
        while internal_running:
            try:
                operation = input("Enter an operation... (+, -, *, /, ^, or STOP to stop)\n")
                #stop if asked
                if operation.strip() == "STOP":
                    running = False
                    internal_running = False
                    continue
                new_oper = operation.strip()[0]
                # fancy dict
                operation_dict = {
                    "+": math_funcs.add,
                    "-": math_funcs.subt,
                    "*": math_funcs.mult,
                    "/": math_funcs.div,
                    "^": math_funcs.custom_pow
                }
                if new_oper not in operation_dict:
                    raise KeyError("not valid operation")
                else:
                    # get numbers and convert to arabic numeral
                    num_x = math_funcs.to_normal(input("Input a roman numeral...\n").strip())
                    num_y = math_funcs.to_normal(input("Input another roman numeral...\n").strip())
                    if num_x is None or num_y is None:
                        raise ValueError("Invalid roman numerals")
                    #output result in roman numeral
                    print(f"Result: {math_funcs.to_roman(operation_dict[new_oper](num_x, num_y))}")
            except KeyError:
                print("That's not a valid input. Try again...")
            except ValueError as e:
                print(f"Error: {e}")
            else:
                #end valid input loop if no except
                internal_running = False
                    
                

