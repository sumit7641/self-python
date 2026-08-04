while True:
    word = input("Enter a word: ").strip().lower()
    if word == "end!":
         print("See you next time.")
         break
    for line in word:
         print(line)
    print("Total letters: ",len(word))