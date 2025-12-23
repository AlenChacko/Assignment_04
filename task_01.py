# Reading sample.txt with proper error handling

import os

file="sample.txt"
try:
    if os.path.exists(file):
        with open(file,"r") as fh:
            for line_no,line in enumerate(fh,start=1):
                print(f"Line {line_no} : {line.strip()}")
    else:
        raise FileNotFoundError("File not exist")
except FileNotFoundError as err:
    print(f"Error:{err}")

