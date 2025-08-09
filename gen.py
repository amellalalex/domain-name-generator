# Get input from user
raw_words = raw_input("Enter keywords to use in combinations: ")
raw_words += ' '
word_comb = input("Enter length of word combinations (2 or 3): ")

# Separate words
words = []
next_word = ""
for c in raw_words:
  if c == ' ':
    words.append(next_word)
    next_word = ""
  else:
    next_word += c

# Print word combinations 
for word1 in words:
  for word2 in words:
    # 2 word combos
    if word_comb == 2:
      # Skip repeats
      if word1 == word2:
        continue 
      
      # Print word combination 
      print(word1 + word2 + ".com")
    # 3 word combos
    elif word_comb == 3:
      for word3 in words:
        # Skip repeats of the same word
        if word1 == word2 or word2 == word3:
          continue
        
        # Print word combination with .com
        print(word1 + word2 + word3 + ".com")
    else:
      print(word_comb + " is not a valid number of combinations (2 or 3)")