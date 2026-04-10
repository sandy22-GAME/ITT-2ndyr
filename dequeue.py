from collections import Counter
list1 =[1,2,3,4,5]
list2 =[1,2,3,4,4,5]
sub = Counter(list2) - Counter(list1)
print (list(sub.elements()))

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

from collections import defaultdict
words = ["python", "java", "go", "c", "ruby", "php"]
groups = defaultdict(list)
for w in words:
    groups[len(w)].append(w)
print(dict(groups))