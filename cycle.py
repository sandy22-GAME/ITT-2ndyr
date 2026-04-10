cat cycle.py 
import itertools
numbers = [5, 10, 15]
cycler = itertools.cycle(numbers)
result = list(itertools.islice(cycler, 9))
print(result)
