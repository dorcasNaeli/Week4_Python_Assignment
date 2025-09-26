with open("input.txt", "r") as input_file :
    contents = input_file.read()

    word_count = len(contents.split())

with open("input.txt", "r") as input_file :
    with open("output.txt", "a") as output_file :
        for line in input_file :
            new = line.upper()
            output_file.write(new)
        output_file.write(f"the word count is {word_count}")

print("Successful!")




    



