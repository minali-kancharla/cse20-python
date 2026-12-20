def analyze_file():
    filename = input("Enter the filename: ")
    with open(filename, 'r') as file:
        lines = file.readlines()
            
        num_lines = len(lines)
        num_words = 0
        num_chars = 0            
        
        for line in lines:
            num_chars += len(line)
            words = line.split()
            num_words += len(words)
            
        avg_words = num_words / num_lines if num_lines > 0 else 0
            
        print(f"Total number of lines: {num_lines}")
        print(f"Total number of words: {num_words}")
        print(f"Total number of characters (including spaces): {num_chars}")
        print(f"Average number of words per line: {avg_words:.2f}")
            
if __name__ == "__main__":
    analyze_file()