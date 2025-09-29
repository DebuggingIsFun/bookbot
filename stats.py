def get_num_words(book_string):
    split_string = book_string.split()
    word_count = len(split_string)
    return word_count

def get_num_char(book_string):
    char_count = {}
    text_lowerd = book_string.lower()
    for char in text_lowerd:
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1
    return char_count

def get_sorted_num_char(dict_to_sort):
    return dict(sorted(dict_to_sort.items(), key=lambda item: item[1], reverse=True))
