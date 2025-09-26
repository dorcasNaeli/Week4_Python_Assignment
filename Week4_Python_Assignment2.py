file_name = input("Please provide a filename(eg. work.txt): ")

try :
    with open(file_name, "r") as file :
        file.read()
# if file does not exist 
except FileNotFoundError :
    print("This file does not exist. Please check the filename.")
# if file can not be read
except PermissionError :
    print("File cannot be read, you do not have permission to access it.")
# any other error that is not accounted for
except:
    print("An error has occured.")


