# Runtime Complexity: O(n) where n is the number of tokens in the text file
def tokenize(TextFilePath):
    with open(TextFilePath, 'r') as file:
        text = file.read()

    # Remove punctuation and convert to lowercase
    text = ''.join(char.lower() if char.isalnum() or char.isspace() else ' ' for char in text)
    
    # Split into tokens
    tokens = text.split()
    
    return tokens

# Runtime Complexity: O(n) where n is the number of tokens in the text file
def computeWordFrequencies(tokens):
    token_freq = {}
    # Each token, append to dictionary and count frequency
    for token in tokens:
        token_freq[token] = token_freq.get(token, 0) + 1

    return token_freq

# Runtime Complexity: O(n) where n is the number of unique tokens
def printFrequencies(frequencies):
    for token, freq in frequencies.items():
        print(f"{token} -> {freq}")

if __name__ == "__main__":
    tokens = tokenize('Assignment1/input1.txt')
    frequencies = computeWordFrequencies(tokens)
    printFrequencies(frequencies)

    tokens = tokenize('Assignment1/input2.txt')
    frequencies = computeWordFrequencies(tokens)
    printFrequencies(frequencies)