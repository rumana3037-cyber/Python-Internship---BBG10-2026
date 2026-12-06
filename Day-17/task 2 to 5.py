# --- Task 2: Custom Iterator Class EvenNumbers ---
class EvenNumbers:
    def __init__(self, n):
        self.n = n
        self.count = 0
        self.current = 2

    def __iter__(self):
        return self

    def __next__(self):
        if self.count < self.n:
            val = self.current
            self.current += 2
            self.count += 1
            return val
        raise StopIteration


print("--- Task 2 ---")
for num in EvenNumbers(4):
    print(num)


# --- Task 3: Generator Function filter_positive ---
def filter_positive(numbers):
    for num in numbers:
        if num > 0:
            yield num


print("\n--- Task 3 ---")
sample_list = [3, -1, 7, -9, 0, 5, -2]
for positive_num in filter_positive(sample_list):
    print(positive_num)


# --- Task 4: Generator Expression for First 5 Cubes ---
print("\n--- Task 4 ---")
cubes_gen = (x ** 3 for x in range(1, 6))
cubes_list = list(cubes_gen)
print(cubes_list)


# --- Task 5: Infinite Generator natural_numbers ---
def natural_numbers():
    num = 1
    while True:
        yield num
        num += 1


print("\n--- Task 5 ---")
gen = natural_numbers()
for _ in range(8):
    print(next(gen))