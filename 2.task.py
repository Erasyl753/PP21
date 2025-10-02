# 1
def grams_to_ounces(grams):
    return 28.3495231 * grams


# 2
def fahrenheit_to_centigrade(F):
    return (5 / 9) * (F - 32)


# 3
def solve(numheads, numlegs):
    for chickens in range(numheads + 1):
        rabbits = numheads - chickens
        if chickens * 2 + rabbits * 4 == numlegs:
            return chickens, rabbits
    return None


# 4
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def filter_prime(numbers):
    return [x for x in numbers if is_prime(x)]


# 5
from itertools import permutations
def print_permutations(s):
    perms = permutations(s)
    for p in perms:
        print("".join(p))


# 6
def reverse_sentence(s):
    words = s.split()
    return " ".join(words[::-1])


# 7
def has_33(nums):
    for i in range(len(nums) - 1):
        if nums[i] == 3 and nums[i+1] == 3:
            return True
    return False


# 8
def spy_game(nums):
    code = [0, 0, 7]
    j = 0
    for x in nums:
        if x == code[j]:
            j += 1
            if j == 3:
                return True
    return False


# 9
import math
def sphere_volume(r):
    return (4/3) * math.pi * (r**3)


# 10
def unique_list(lst):
    new_list = []
    for x in lst:
        if x not in new_list:
            new_list.append(x)
    return new_list


# 11
def is_palindrome(word):
    word = word.replace(" ", "").lower()
    return word == word[::-1]


# 12
def histogram(lst):
    for num in lst:
        print("*" * num)


# 13
import random
def guess_game():
    print("Hello! What is your name?")
    name = input()
    print(f"Well, {name}, I am thinking of a number between 1 and 20.")

    secret = random.randint(1, 20)
    tries = 0

    while True:
        print("Take a guess.")
        guess = int(input())
        tries += 1

        if guess < secret:
            print("Your guess is too low.")
        elif guess > secret:
            print("Your guess is too high.")
        else:
            print(f"Good job, {name}! You guessed my number in {tries} guesses!")
            break


# 14
if __name__ == "__main__":
    print("1) 100 грамм = ", grams_to_ounces(100), "унция")
    print("2) 212F -> ", fahrenheit_to_centigrade(212), "C")
    print("3) Тауық пен қоян: ", solve(35, 94))
    print("4) Жай сандар: ", filter_prime([1, 2, 3, 4, 5, 9, 11]))
    print("6) Кері сөйлем: ", reverse_sentence("We are ready"))
    print("7) has_33: ", has_33([1,3,3]))
    print("8) spy_game: ", spy_game([1,2,4,0,0,7,5]))
    print("9) Шар көлемі: ", sphere_volume(5))
    print("10) Уникалды: ", unique_list([1,2,2,3,4,4,5]))
    print("11) madam палиндром ба? ", is_palindrome("madam"))
    print("12) Гистограмма: ")
    histogram([4, 9, 7])
