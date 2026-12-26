#count word frequency

sentence = "My name is shakthi"

words = sentence.split()
frequency={}

for word in words:
    frequency[word]=frequency.get(word,0)+2

print(frequency)