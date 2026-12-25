from random import shuffle
import time

people = ['Alice', 'James', 'Maria', 'Oliver', 'Sofia', 'Noah', 'Emma', 'Liam', 'Grace', 'Ethan', 'Mia', 'Lucas', 'Zoe', 'Daniel', 'Ava', 'Henry', 'Lily', 'Jack', 'Nina', 'Oscar']
plants = ['apple', 'banana', 'carrot', 'spinach', 'orange', 'potato', 'grape', 'broccoli', 'pear', 'tomato', 'mango', 'onion', 'peach', 'cucumber', 'cherry', 'pepper', 'lemon', 'pumpkin', 'plum', 'lettuce']
animals = ['dog', 'cat', 'elephant', 'tiger', 'rabbit', 'dolphin', 'eagle', 'giraffe', 'fox', 'penguin', 'turtle', 'horse', 'koala', 'wolf', 'parrot', 'zebra', 'otter', 'bear', 'kangaroo', 'owl']

shuffle(people)
shuffle(plants)
shuffle(animals)
def time_br(f):
    def w(*a):
        t = time.perf_counter()
        r = f(*a)
        print(f"Время: {time.perf_counter()-t:.6f} с")
        return r
    return w
@time_br
def exponential_search(lst, target):
    if not lst:
        return "This target doesn't exist"

    if lst[0] == target:
        return 0

    bound = 1
    while bound < len(lst) and lst[bound] < target:
        bound *= 2

    left = bound // 2
    right = min(bound, len(lst) - 1)

    while left <= right:
        middle = (left + right) // 2
        if lst[middle] == target:
            return middle
        if lst[middle] < target:
            left = middle + 1
        else:
            right = middle - 1

    return "This target doesn't exist"

def exponential_search_in_lists(lists, target):
    return [exponential_search(a, target) for a in lists]

people_target, plants_target, animals_target = input("What people would you like to search for? "), input("What plant would you like to search for? "), input("What animal would you like to search for? ")
people_index = exponential_search(sorted(people), people_target)
plants_index = exponential_search(sorted(plants), plants_target)
animals_index = exponential_search(sorted(animals), animals_target)
print()
print(f"people index: {people_index}")
print(f"plants index: {plants_index}")
print(f"animals index: {animals_index}")
