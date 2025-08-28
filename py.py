def modify_line(line):
    """
    Modify the line as needed.
    For demonstration, we convert each line to uppercase.
    """
    return line.upper()

def main():
    # Ask user for the filename
    input_filename = input("Enter the filename to read: ")
    output_filename = "modified_" + input_filename  # New file name

    try:
        # Open the input file for reading
        with open(input_filename, "r") as infile:
            lines = infile.readlines()
        
        # Modify lines
        modified_lines = [modify_line(line) for line in lines]

        # Write modified lines to a new file
        with open(output_filename, "w") as outfile:
            outfile.writelines(modified_lines)
        
        print(f"Modified content has been written to '{output_filename}'.")

    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' does not exist.")
    except PermissionError:
        print(f"Error: You don't have permission to read '{input_filename}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
