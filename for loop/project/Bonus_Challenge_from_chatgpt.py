while True:
    vowels = 0 
    word = input("Enter a word: ").strip().lower()
    if word == "end!":
         print("See you next time.")
         break
    for line in word:
         if line in "aeiou":
              vowels += 1
         print(line)
    print("Total letters: ",len(word))
    print("total vowels: ",vowels)