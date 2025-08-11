def word_count(doc):
    num_words = str(len(doc.split()))
    message = "Found " + num_words + " total words"
    return message

def char_count(doc):
    dict = {}
    for char in doc.lower():
        if char in dict:
            count = dict[char] + 1
            dict.update({char: count})
        else:
            dict.update({char: 1})
    return dict

def book_sort(dict):
    listed = []
    for i, j in dict.items():
        listed.append({'char': i, 'num': j})
    listed.sort(reverse=True, key=sort_helper)
    return listed

def sort_helper(items):
    return items['num']