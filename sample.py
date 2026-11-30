class CleanTextException(Exception):
    """A class to clean text data."""

    def __init__(self, message="Invalid input for clean text processing."):
        self.message = message
        super().__init__(self.message)


def normalise_spaces(text):
    """Remove spaces at both ends and squeeze repeated spaces into one."""
    print("normalise_spaces method",text.strip())
    return " ".join(text.split())  # YOU: replace this line


 
# def mask_phone(word):
#     """A phone number is exactly 10 digits. Keep only the last 4 digits."""
#     return "XXXXXX" + word[-4:] if len(word) == 10 and word.isdigit() else CleanTextException()  
 
def unique_lines(lines):
    #  ask = set(lines)
     list_unique = []
     for line in lines:
         if line not in list_unique:
            list_unique.append(line)
         else: 
             continue  
     return list_unique

def word_counts(text:str):
    """Count how many times each word appears, ignoring upper and lower case."""
    keyvalues=dict()
    type(keyvalues)
    for val in text.lower().split():
        if val not in keyvalues:
         keyvalues.update({val: 1})
        else:
            sec2=keyvalues.get(val)
            keyvalues.update({val:sec2+1})

    return keyvalues

    
       
def mask_pan(word:str):
    """A PAN looks like ABCDE1234F: 5 letters, 4 digits, 1 letter. Keep only the last 4 characters."""
    return "******"+word[6:]

    
def mask_phone(word):
    """A phone number is exactly 10 digits. Keep only the last 4 digits."""
    if word.isdigit() and len(word)==10:
        return "XXXXXX"+word[6:]
    return word
   

print(normalise_spaces("  Hello,   I applied for a home loan   last week.  "))  
print("mask phone number",mask_phone("9876543510"))  
print(unique_lines(["deependra","singh","deependra","singh"]))
print("mask pan",mask_pan("ABCDE1234F"))
print("word count ",word_counts("ABCDEA1234F A A B B a"))







