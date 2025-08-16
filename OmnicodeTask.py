import re
from collections import Counter

usedText = input("Enter train text")
minQuantity = int(input("Enter the number you want for frequency"))
sentence = input("Enter sentence")

def normalizeText(text):
    normalizedText = re.sub(r'[^a-z\s]', '', text.lower())
    return normalizedText


normalizedText = normalizeText(usedText)

def subworder(word):
    arraySubwords = []
    for i in range(len(word)):
        for j in range(i+1, len(word) + 1):
            arraySubwords.append(word[i:j])
    return arraySubwords

def buildVocap(text, minFreq):
    arrayFromText = text.split()
    vocabCounter = Counter()
    for word in arrayFromText:
        subwords = subworder(word)
        vocabCounter.update(subwords)

    vocab = {subword for subword, count in vocabCounter.items() if count >= minFreq}
    return vocab

vocabulary = buildVocap(normalizedText, minQuantity)

def tokenizeWithVocab(text, vocab) -> list:
    text = normalizeText(text)
    i = 0
    tokens = []
    while i < len(text):
        match = None
        for j in range(len(text), i, -1):
            sb = text[i:j]
            if sb in vocab:
                match = sb
                break
        if match:
            tokens.append(match)
            i += len(match)
        else:
            tokens.append(text[i])
            i += 1
    return tokens

finalResult = tokenizeWithVocab(sentence, vocabulary)
print(finalResult)
