# Runtime Complexity: O(n) where n is the number of chars in the text file
# Each char is checked once, appending tokens and joining chars are O(1) amortized.
def tokenize(TextFilePath):
    tokens = []
    try:
        # Read with utf-8 and replace undecodable bytes so we don't crash on strange files.
        with open(TextFilePath, 'r', encoding='utf-8', errors='replace') as f:
            text = f.read()
    except Exception as e:
        print(f"Error reading {TextFilePath}: {e}")
        return tokens

    current = []  # list of characters for the token we're building
    for char in text:
        try:
            if char.isascii() and char.isalnum():
                current.append(char.lower())
            else:
                # any non-alnum (or non-ascii) closes the current token
                if current:
                    tokens.append(''.join(current))
                    current = []
        except Exception:
            # If some weird character causes an exception, skip it and continue.
            continue
    
    # If file ended while building a token, append it
    if current:
        tokens.append(''.join(current))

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
    def sort_key(item):
        token, freq = item
        # negative frequency for descending order, then alphabetical
        return (-freq, token)

    sorted_freq = sorted(frequencies.items(), key=sort_key)

    for token, freq in sorted_freq:
        print(f"{token} -> {freq}")

if __name__ == "__main__":
    tokens = tokenize('Assignment1/input1.txt')
    frequencies = computeWordFrequencies(tokens)
    printFrequencies(frequencies)

    tokens = tokenize('Assignment1/input2.txt')
    frequencies = computeWordFrequencies(tokens)
    printFrequencies(frequencies)