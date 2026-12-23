def Check(ch):
    if ch in "aeiouAEIOU":
        print("Vowel")
    else:
        print("Consonant")

a = input("Enter a character: ")
Check(a)