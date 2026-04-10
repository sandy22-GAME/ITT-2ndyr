from collections import defaultdict
words = ["python", "java", "go", "c", "ruby", "php"]
groups = defaultdict(list)
for w in words:
    groups[len(w)].append(w)
print(dict(groups))