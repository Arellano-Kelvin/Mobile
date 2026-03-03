from pathlib import Path

def analyze_and_copy(source_path, dest_path):
    # Make the path objects
    src = Path(source_path)
    dst = Path(dest_path)

    # Variables to keep track of counts
    vowels_count = 0
    sentence_count = 0
    paragraph_count = 0
    vowels = "aeiouAEIOU"

    # Make sure the file is actually there
    if src.exists() == False:
        print("Source file not found!")
    else:
        # Open the first file to read it
        file_in = src.open('r')
        content = file_in.readlines() # Read everything into a list of lines
        file_in.close()

        # Open the second file to write to it
        file_out = dst.open('w')

        for line in content:
            # Write the line to the new file
            file_out.write(line)

            # Count vowels by looking at every letter
            for char in line:
                if char in vowels:
                    vowels_count = vowels_count + 1
            
            # Count sentences by checking for dots, exclamation points, etc.
            # I'll just check them one by one
            sentence_count = sentence_count + line.count('.')
            sentence_count = sentence_count + line.count('!')
            sentence_count = sentence_count + line.count('?')

            # If the line isn't empty, it's a paragraph
            if line.strip() != "":
                paragraph_count = paragraph_count + 1
        
        file_out.close()

        # Get the size
        status = src.stat()
        file_size = status.st_size

        # Print the results
        print("Analysis Complete:")
        print("------------------")
        print("Vowels found: " + str(vowels_count))
        print("Sentences: " + str(sentence_count))
        print("Paragraphs: " + str(paragraph_count))
        print("File Size: " + str(file_size) + " bytes")

# Calling the function
analyze_and_copy('example.txt', 'copy_example.txt')


# Function to count words, lines, and characters
def count_everything(file_name):
    path = Path(file_name)
    
    # We start everything at zero
    lines = 0
    words = 0
    characters = 0

    if path.exists():
        f = path.open('r')
        # We look at every line one by one
        for line in f:
            lines = lines + 1
            
            # To count words, we split the line by spaces
            word_list = line.split()
            words = words + len(word_list)
            
            # Characters is just the length of the whole line
            characters = characters + len(line)
        f.close()

        print("File: " + str(file_name))
        print("Lines: " + str(lines))
        print("Words: " + str(words))
        print("Characters: " + str(characters))
    else:
        print("I couldn't find that file!")

# Function to put two files into one new file
def merge_files(file1, file2, new_file):
    p1 = Path(file1)
    p2 = Path(file2)
    p_out = Path(new_file)

    # Open the new file to write
    output = p_out.open('w')

    # Read the first one and write it
    f1 = p1.open('r')
    output.write(f1.read())
    f1.close()

    # Add a tiny gap so they don't touch
    output.write("\n")

    # Read the second one and write it
    f2 = p2.open('r')
    output.write(f2.read())
    f2.close()

    output.close()
    print("Files merged into " + str(new_file))

# Function to see how many times a word appears
def find_word_frequency(file_name, word_to_find):
    path = Path(file_name)
    count = 0

    if path.exists():
        f = path.open('r')
        for line in f:
            # We make everything lowercase so it matches better
            words_in_line = line.lower().split()
            for w in words_in_line:
                # Remove dots or commas so the word matches
                clean_word = w.replace(".", "").replace(",", "")
                if clean_word == word_to_find.lower():
                    count = count + 1
        f.close()
        
        print("The word '" + word_to_find + "' appeared " + str(count) + " times.")
    else:
        print("File not found for frequency check.")

# Testing the new functions
count_everything('example.txt')
merge_files('example.txt', 'copy_example.txt', 'big_merged_file.txt')
find_word_frequency('example.txt', 'Python')
