import sys

from stats import get_num_words
from stats import get_num_char
from stats import get_sorted_num_char



def print_analysis(num_words, sorted_count, filepath):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for char, count in sorted_count.items():
        print(f"{char}: {count}")
    print("============= END ===============")

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
        return file_contents

def main():

    if len(sys.argv) !=2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        filepath = sys.argv[1]

    book_content = get_book_text(filepath)
    
    num_words = get_num_words(book_content)
    char_count = get_num_char(book_content)
    sorted_count = get_sorted_num_char(char_count)

    print_analysis(num_words, sorted_count, filepath)

if __name__ == "__main__":
    main()
