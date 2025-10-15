from PartA import *
import sys

# Runtime Complexity: O(n log n + m log m) where n and m are the number of unique tokens in the two files. Each token from the first is compared against the second.

# Tokenizing both files is O(n + m) where n and m are the number of tokens in each file.
# Converting to sets is O(n + m)
# Sorting unique tokens is O(n log n + m log m)
# Intersecting sorted lists is O(n + m)
def intersect(file1, file2):
    try:
        # Tokenize both files
        tokens1 = tokenize(file1)
        tokens2 = tokenize(file2)
    except Exception as e:
        print(f"Error reading files: {e}")
        return 0

    # Convert token lists to sets of unique words and sort them
    set1 = sorted(set(tokens1))
    set2 = sorted(set(tokens2))

    # Compute intersection
    common_tokens = []
    i, j = 0, 0
    while i < len(set1) and j < len(set2):
        if set1[i] == set2[j]:
            common_tokens.append(set1[i])
            i += 1
            j += 1
        elif set1[i] < set2[j]:
            i += 1
        else:
            j += 1

    print(f"Common tokens: Reached end")
    return len(common_tokens)

# Overall: O(n log n + m log m) where n and m are the number of tokens in file1 and file2 respectively.
if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 PartB.py <file1> <file2>")
        sys.exit(1)

    file1, file2 = sys.argv[1], sys.argv[2]

    count = intersect(file1, file2)
    print(count)
