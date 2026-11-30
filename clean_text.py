"""clean_text.py: clean and mask a customer message before it goes to a model (Session 3 lab)

Fill in each function body. Do not change the function names: the tests call them.
Check your work from the adv-genai folder:  uv run pytest tests/test_s03.py
"""


def normalise_spaces(text):
    """Remove spaces at both ends and squeeze repeated spaces into one."""
    return " ".join(text.split())  # YOU: replace this line


def mask_pan(word:str):
    """A PAN looks like ABCDE1234F: 5 letters, 4 digits, 1 letter. Keep only the last 4 characters."""
    return "XXXXXX"+word[6:]


def mask_phone(word:str):
    """A phone number is exactly 10 digits. Keep only the last 4 digits."""
    if word.isdigit() and len(word)==10:
        return "XXXXXX"+word[6]
    return str


def unique_lines(lines):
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

# My PAN is XXXXXX234F and phone XXXXXX3210
import re

def mask_message(text):
    """Clean the spaces, then mask every PAN and phone number in the message."""
    text = normalise_spaces(text)

    # Mask PAN: ABCDE1234F -> XXXXXX234F
    text = re.sub(
        r'\b[A-Z]{5}[0-9]{4}[A-Z]\b',
        lambda m: 'X' * 6 + m.group(0)[6:],
        text,
        flags=re.IGNORECASE
    )

    # Mask phone: 9876543210 -> XXXXXX3210
    text = re.sub(
        r'\b(?:\+91[-\s]?)?([6-9]\d{9})\b',
        lambda m: 'XXXXXX' + m.group(1)[6:],
        text
    )

    return text


MESSAGES = [
    "  Hello,   I applied for a home loan   last week.  ",
    "My PAN is ABCDE1234F and my phone is 9876543210",
    "My PAN is ABCDE1234F and my phone is 9876543210",
    "Please   call me back about the loan  status",
]

if __name__ == "__main__":
    for line in unique_lines(MESSAGES):
        print(mask_message(line))
    print(word_counts("Loan status please. Home loan status"))
