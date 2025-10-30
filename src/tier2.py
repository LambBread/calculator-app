import math_funcs
def multi_number():
    running = True
    #run until STOP typed in operation selection
    while running:
        # internal loop running until valid operation
        internal_running = True
        while internal_running:
            try:
                operation = input("Enter an operation...\n(+, -, *, /, ^, & = tetration, or STOP to stop)\n")
                # stop if asked
                if operation.strip() == "STOP":
                    running = False
                    internal_running = False
                    continue
                #get main symbol
                operation = operation.lstrip().rstrip()[0]
                #fancy dict
                operation_dict = {
                    "+": math_funcs.add,
                    "-": math_funcs.subt,
                    "*": math_funcs.mult,
                    "/": math_funcs.div,
                    "^": math_funcs.custom_pow,
                    "&": math_funcs.custom_tetr
                }
                # raise error if not in dict
                if operation not in operation_dict:
                    raise KeyError("Not valid operation")
                else:
                    numbers = []
                    # get two required numbers from user
                    numbers.append(float(input("Enter a number...\n")))
                    numbers.append(float(input("Enter another number...\n")))
                    # add more numbers until asked to stop
                    internal_running2 = True
                    while internal_running2:
                        to_add = input("Enter another number... (Type STOP to stop)\n")
                        # stop if asked
                        if to_add.strip() == "STOP":
                            internal_running2 = False
                            continue
                        # add to list
                        numbers.append(float(to_add))
                    #run operation on required nums
                    result = operation_dict[operation](numbers[0], numbers[1])
                    #do other nums if there are other nums
                    if len(numbers) > 2:
                        for i in numbers[2:]:
                            result = operation_dict[operation](result, i)
                            # should maybe add proper math order
                            # for exponentiation and tetration
                            # currently does (3^3)^3 instead of 3^(3^3) for example
                    #print result
                    print(f"Result: {result}")
            # wrong operation
            except KeyError:
                print("That's not a valid operation. Try again...")
            # converting invalid string to int or divide by zero / negative tetration
            except ValueError as e:
                print(f"Error: {e}")
            # break when valid operation
            else:
                internal_running = False

                        
