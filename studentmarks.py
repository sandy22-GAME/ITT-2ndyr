$cat *

from collections import defaultdict
data = [("Alice", 85), ("Bob", 78), ("Alice", 92), ("Bob", 88)]
marks_dict = defaultdict(list)
for name, mark in data:
    marks_dict[name].append(mark)
print(dict(marks_dict))
from collections import Counter
nums = [5, 3, 5, 2, 3, 1, 4, 1, 2]
counts = Counter(nums)
numbers = [num for num, count in counts.items() if count == 1]

print(numbers)

