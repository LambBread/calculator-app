import math_funcs
def basic_calc():
    running = True
    # runs until STOP typed in operation selection
    while running:
        #lol replaced break with flag and continue
        internal_running = True
        # internal loop runs until a valid input is inputted
        while internal_running:
            try:
                operation = input("Enter an operation... (+, -, *, /, ^, or STOP to stop)\n")
                # if asking to stop then stop
                if operation.strip() == "STOP":
                    running = False
                    internal_running = False
                    continue
                operation = operation.strip()[0]
                # fancy dict of functions
                operation_dict = {
                    "+": math_funcs.add,
                    "-": math_funcs.subt,
                    "*": math_funcs.mult,
                    "/": math_funcs.div,
                    "^": math_funcs.custom_pow
                }
                # raise error if not valid operation
                if operation not in operation_dict:
                    raise KeyError("not valid operation")
                else:
                    # get two numbers from user
                    number_x = float(input("Enter a number...\n"))
                    number_y = float(input("Enter another number...\n"))
                    print(f"Result: {operation_dict[operation](number_x, number_y)}")
            except KeyError:
                print("That's not a valid operation. Try again...")
            except ValueError as e:
                print(f"Error: {e}")
            else:
                internal_running = False

