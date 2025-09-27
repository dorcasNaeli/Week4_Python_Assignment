# takes a user defined file, modify the content and adds them to another file.
# was locally tested by input.txt file

# function to read from a file
def read_file(filename) :
    with open(filename, "r") as file : 
        contents = file.read()

# function to modify the content of a file(change to uppercase)
def modify_content(filename) :
    with open(filename, "r") as file :
        new_content = ""
        for line in file :
            new_content += line.upper()
        return new_content
        

# function to write modified contents to a new file:
def new_file(newfilename, modified_content) :
    with open(newfilename, "w") as newfile :
        newfile.write(modified_content)


# calling the functions
userfile = input("Please provide a filename: ")

# read file or handle errors accordingly
try :
    original_content = read_file(userfile)
except FileNotFoundError :
    print("This file does not exist. Please check the filename.")
except PermissionError :
    print("File cannot be read, you do not have permission to access it.")
except:
    print("An error has occured.")
else:
    # modify original content to a variable
    modifications = modify_content(userfile)
    
    # open new file and add the modified contents to it
    new_file("output.txt", modifications)

    print("Changes made successfully!")




