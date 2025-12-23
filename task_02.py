# Taking user input and writing to the file output.txt with exceptions handled

import os

file_path="output.txt"

try:
    # taking first input
    user_input_1 = str(input("Enter text to write to the file: "))
    with open(file_path,"w") as file:
        file.write(f"{user_input_1}\n")
    print("Data successfully written to output.txt")

    # taking second input
    user_input_2 = str(input("Enter additional text to append: "))
    with open(file_path,"a") as file:
        file.write(f"{user_input_2}\n")
    print("Data successfully appended.")

    # reading output.txt
    if os.path.exists(file_path):
        with open(file_path,"r") as file:
            print(f"Final content of output.txt:\n")
            for line in file:
                print(line.strip())
    else:
        raise FileNotFoundError("Error: File not found")



except FileNotFoundError as err:
    print(f"Error:{err}")

finally:
    print("Operation completed!!!")