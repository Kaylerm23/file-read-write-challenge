# File Read & Write Challenge
# Author: [Your Name]

def main():
    filename = input("Please enter the file you want to read: ")
    
    try:
        with open(filename, 'r') as file:
            data = file.read()
    except FileNotFoundError:
        print("Oops! That file doesn’t exist.")
        return
    except IOError:
        print("Sorry, I can't read that file.")
        return
    
    # Example modification: reverse the content
    new_data = data[::-1]
    
    new_filename = "new_" + filename
    try:
        with open(new_filename, 'w') as new_file:
            new_file.write(new_data)
        print(f"Success! The modified file is saved as {new_filename}")
    except IOError:
        print("Error: Could not write to the new file.")

if __name__ == "__main__":
    main()
