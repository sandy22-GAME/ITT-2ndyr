$c
import re
from collections import Counter
user_input = input("Enter the paragraph: ")

def analyze_user_input(text):
    clean_text = re.sub(r'[^\w\s]', '', text).lower()
    words = clean_text.split()

    if not words:
        return "No words found.", None, 0

    word_counts = Counter(words)

    repeated = {word: count for word, count in word_counts.items() if count > 1}

    longest_word = max(words, key=len)

    return repeated, longest_word, len(longest_word)


repeated, longest, length = analyze_user_input(user_input)

print("\n" + "="*32)
print("      PARAGRAPH REPEATED")
print("="*32)

print(f"1. Repeated Words & Counts:")
if repeated:
    for word, count in repeated.items():
        print(f"   - {word}: {count} times")
else:
    print("   - No repeated words found.")

print(f"\n2. Longest Word Identified:")
print(f"   - Word: '{longest}'")
print(f"   - Length: {length} characters")
print("="*32)
[24bcsl09@mepcolinux ITT]$cat twonumvariable.py
from sympy import symbols, eqn ,solve
x, y= symbols('xy')
eqn = x,y