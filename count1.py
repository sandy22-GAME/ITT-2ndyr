
from collections import deque
nums = [1, 2, 3, 4, 5, 6]
window_size = 3
d = deque(maxlen=window_size)

for n in nums:
    d.append(n)
    if len(d) == window_size:
        print(sum(d))

from collections import Counter
list1 =[1,2,3,4,5]
list2 =[1,2,3,4,4,5]
sub = Counter(list2) - Counter(list1)
print (list(sub.elements()))

