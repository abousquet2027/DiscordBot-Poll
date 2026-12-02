import re

def is_gibberish(text):
    text = text.strip().lower()

    if not text:
        return True

    letters = ''.join(c for c in text if c.isalpha())

    if not letters: 
        return True


    if re.search(r'(.)\1{3,}', text):
        return True


    if len(letters) / len(text) <0.5:
        return True

   

    if re.search(r'[bcdfghjklmnpqrstvwxyz]{4,}', text):
        return True

    if re.search(r'[aeiou]{4,}', text):
        return True

    if re.search(r'[qxz]{2,}|j{3,}', letters):
        return True

    
    vowels = sum(c in "aeiou" for c in letters)
    vowel_ratio = vowels / len(letters)

    if len(letters) >= 8:
            if vowel_ratio < 0.15 or vowel_ratio > 0.80:
                return True

    
    
    if re.search(r'(.{2,3})\1{2,}', text):
        return True
    
    if re.search(r'qwerty|asdfgh|zxcvbn', text):
        return True
    return False

user_input = input("Enter text: ")

if is_gibberish(user_input):
    print("No Gibberish Allowed!")

else:
    print("input accepted")