word = input("enter a word:")
reversed_word = word[::-1]
if word.lower() == reversed_word.lower():
    print("palindrome")
else:
    print("not a palindrome")