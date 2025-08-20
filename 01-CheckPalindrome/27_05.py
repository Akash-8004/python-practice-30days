
def check_palin(word):
    lowerCase = word.lower()
    reverse = lowerCase[::-1]

    if lowerCase == reverse:
        print(f"{word} is a palindrome.")
    else:
        print(f"{word} is not a palindrome.")


input = str(input("Enter a word: "))
check_palin(input)