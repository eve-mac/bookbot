import sys

from stats import word_count, char_count, book_sort

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

def main():
    args = sys.argv
    if len(args) != 2:
        #print('Usage: python3 main.py <path_to_book>')
        sys.exit('Usage: python3 main.py <path_to_book>')
    else:
        filepath = args[1]
        book = get_book_text(filepath)
        word_total = word_count(book)
        char_total = char_count(book)
        sort_char = book_sort(char_total)
        print("============BOOKBOT============") 
        print("Analyzing book found at " + filepath)
        print("------------Word Count------------")
        print(word_total)
        print("------------Character Count------------")
        for item in sort_char:
            if item['char'].isalpha():
                print(f"{item['char']}: {item['num']}")
        

if __name__ == '__main__':
    main()