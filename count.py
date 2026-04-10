cat count.py 
import itertools
count = itertools.count(start=10)
first_five = list(itertools.islice(count, 5))
print(first_five)
