from collections import OrderedDict
s = "swiss"
char_counts = OrderedDict()
for char in s:
    char_counts[char] = char_counts.get(char, 0) + 1
for char, count in char_counts.items():
    if count == 1:
        print(char)
        break


from collections import Counter
s ='aabbccddeeffgg'
print(len(set(Counter(s).values())) ==1)