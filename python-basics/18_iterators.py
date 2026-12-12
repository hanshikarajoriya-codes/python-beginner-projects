# iterable vs iterator
nums = [1, 2, 3]
it = iter(nums)
print(type(it))

# next() gets one item at a time
print(next(it))
print(next(it))
print(next(it))
# print(next(it))   # uncomment to see StopIteration

# a for loop does this for you
for n in nums:
    print(n)

# strings, tuples, sets and dicts are iterable too
for ch in iter("Hi"):
    print(ch)

# default value instead of an error
it2 = iter([10])
print(next(it2, "empty"))
print(next(it2, "empty"))

# custom iterator class
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value

for n in Countdown(3):
    print(n)

# generator: an easier way to make an iterator
def squares(limit):
    for i in range(1, limit + 1):
        yield i * i

for s in squares(4):
    print(s)

print(list(squares(3)))

# generator expression
evens = (n for n in range(10) if n % 2 == 0)
print(next(evens), next(evens))
print(sum(n for n in range(1, 5)))

# iterators are used up after one pass
it3 = iter([1, 2])
print(list(it3))
print(list(it3))

#Output:
<class 'list_iterator'>
1
2
3
1
2
3
H
i
10
empty
3
2
1
1
4
9
16
[1, 4, 9]
0 2
10
[1, 2]
[]