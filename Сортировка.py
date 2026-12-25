import random
import time
import tracemalloc

def time_br(f):
    def gg(*a):
        t = time.perf_counter()
        tracemalloc.start()
        r = f(*a)
        peak = tracemalloc.get_traced_memory()[1]
        tracemalloc.stop()
        print(f"Время: {time.perf_counter()-t:.6f} с, Память: {peak/1024:.2f} КБ")
        return r
    return gg

numbers = []
while len(numbers) < 50:
    num = random.randint(0, 50)
    if not num in numbers:
        numbers.append(num)

@time_br
def bubble_sort(numbers):
    for i in range(len(numbers) - 1):
        swapped = False
        for j in range(len(numbers) - 1 - i):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
                swapped = True
        if not swapped:
            break

    return numbers

print(bubble_sort(numbers))
