text = """i love python

i love cricket

python is fun

coding is fun

ai is powerful"""

memory = {}

for line in text.split("\n"):

    words = line.split()

    for i in range(len(words) - 1):

        word = words[i]

        next_word = words[i + 1]

        if word not in memory:

            memory[word] = []

        memory[word].append(next_word)

word = input("Type a word:").lower()

if word in memory:

    options = memory[word]

    best = max(options, key=options.count)

    print("I predict", best)

else:

    print("I have never learned what comes after this word.")