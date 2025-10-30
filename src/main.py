import tier1
import tier2
import tier3
import tier4
def main():
    outer_running = True
    while outer_running:
        # repeat until valid input
        running = True
        while running:
            try:
                # get type of calculator
                calc_type = input("Enter a type of calculator, or STOP to stop...\n(1 - basic)\n(2 - multi-number)\n(3 - roman numeral)\n(4 - BEDMAS)\n")
                calc_dict = {
                    1: tier1.basic_calc,
                    2: tier2.multi_number,
                    3: tier3.roman_calc,
                    4: tier4.bedmas
                }
                if calc_type.strip() == "STOP":
                    outer_running = False
                    running = False
                    continue
                calc_type = int(calc_type)
                # raise error if invalid kind
                if calc_type < 1 or calc_type > 4:
                    raise ValueError("invalid calculator type")
      
                calc_dict[calc_type]()
            # converting non-int or invalid number
            except ValueError:
                print("That's not a valid input. Try again...")
            else:
                # break once valid input is inputted
                running = False
      
if __name__ == "__main__":
    main()
