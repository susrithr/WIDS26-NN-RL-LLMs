"""
Week 1 exercise: evolve random strings into "HELLO WORLD" with a genetic algorithm.

How to work on this file:
  1. Fill in ONE function at a time (start with random_string).
  2. Run the file:  python hello_ga.py
  3. The tests at the bottom tell you if that function works.
  4. Only when ALL tests pass, uncomment main() at the very bottom and watch it evolve!
"""

import random

# ---------------- Settings (try changing these later!) ----------------
TARGET = "HELLO WORLD"
CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ "   # every character a string is allowed to have
POP_SIZE = 100                          # how many strings live in each generation
MUTATION_RATE = 0.01                    # chance that each character gets randomly changed
MAX_GENERATIONS = 1000                  # give up after this many generations


def random_string():
    """
    Make a brand-new random string, the same length as TARGET,
    using only characters from CHARS.

    Example:
        random_string()  ->  "QXZ BLWPAKE"   (different every time)

    Hint: start with an empty string "", then use a loop that runs
    len(TARGET) times. Each time, add random.choice(CHARS) to it.
    """
    # TODO: your code here
    s = ""
    for i in range(len(TARGET)):
        s += random.choice(CHARS)
    return s
    pass


def fitness(s):
    """
    Score a string: count how many positions match TARGET exactly.

    Examples:
        fitness("HELLO WORLD")  ->  11   (perfect)
        fitness("HELLO WORLX")  ->  10
        fitness("XXXXXXXXXXX")  ->  0

    Hint: loop over the indexes with  for i in range(len(TARGET)):
    and compare s[i] with TARGET[i]. Keep a counter.
    """
    # TODO: your code here
    count = 0
    for i in range(len(TARGET)):
        if s[i] == TARGET[i]:
            count += 1
    return count
    pass


def pick_parent(population):
    """
    Choose a parent using a "tournament":
    pick 3 random strings from the population and return the one
    with the highest fitness.

    Example:
        picks "HELQO ABCDE" (6), "XXXXXXXXXXX" (0), "HXLLO WORLD" (10)
        ->  returns "HXLLO WORLD"

    Hint: random.sample(population, 3) gives you 3 random strings.
    Then loop over them and remember the one with the best fitness.
    (Or, if you're curious: max(the_three, key=fitness).)
    """
    # TODO: your code here
    three = random.sample(population, 3)
    best = three[0]
    for x in three:
        if fitness(x) > fitness(best):
            best = x
    return best
    pass


def crossover(a, b):
    """
    Make a child from two parents:
    the first half of parent a + the second half of parent b.

    Example:
        crossover("AAAAAAAAAAA", "BBBBBBBBBBB")  ->  "AAAAABBBBBB"

    Hint: use slicing.  half = len(a) // 2   then   a[:half] and b[half:]
    """
    # TODO: your code here
    half = len(a) // 2
    child = a[:half] + b[half:]
    return child
    pass


def mutate(s, rate=MUTATION_RATE):
    """
    Go through each character of s. With probability `rate`,
    replace it with a random character from CHARS; otherwise keep it.
    Return the new string.

    Example (rate=0.01):
        mutate("HELLO WORLD")  ->  "HELLO WORLD"   (most of the time)
                               ->  "HELLO WOQLD"   (sometimes)

    Hint: strings can't be changed in place, so build a NEW string.
    For each character c in s:
        if random.random() < rate:  add random.choice(CHARS)
        else:                       add c
    """
    # TODO: your code here
    new = ""
    for c in s:
        if random.random() < rate:
            new += random.choice(CHARS)
        else:
            new += c
    return new
    pass


def main():
    """
    Run the whole genetic algorithm.

    Steps:
      1. Make a population: a list of POP_SIZE random strings.
      2. Repeat for each generation (up to MAX_GENERATIONS):
           a. Find the best string in the population (highest fitness).
           b. Print the generation number, the best string and its fitness.
           c. If its fitness == len(TARGET), print "Done!" and stop.
           d. Build the next generation:
                - start a new list containing the best string (so we never lose it)
                - while the new list is smaller than POP_SIZE:
                      pick two parents, crossover, mutate, add the child
           e. Replace the old population with the new one.
      3. If you reach MAX_GENERATIONS, print "Did not converge".

    Example output:
        Gen 0:  HRLQO WBPLE  (4/11)
        Gen 1:  HRLQO WORPE  (6/11)
        ...
        Gen 40: HELLO WORLD  (11/11)
        Done!
    """
    # TODO: your code here
    population = [random_string() for i in range(POP_SIZE)]
    for generation in range(MAX_GENERATIONS):
        best = max(population, key=fitness)
        best_score = fitness(best)
        print(f"Gen {generation}: {best} ({best_score}/{len(TARGET)})")
        if best_score == len(TARGET):
            print("Done!")
            return
        new_population = [best]
        while len(new_population) < POP_SIZE:
            parent1 = pick_parent(population)
            parent2 = pick_parent(population)
            child = crossover(parent1, parent2)
            child = mutate(child)
            new_population.append(child)
        population = new_population
    print("Did not converge")
    pass


# ---------------- Tests: run this file to check your functions ----------------
if __name__ == "__main__":

    # Test 1: random_string
    s = random_string()
    assert s is not None, "random_string returned None - did you forget to return?"
    assert len(s) == len(TARGET), "random_string has the wrong length"
    for c in s:
        assert c in CHARS, "random_string used a character not in CHARS"
    print("random_string: OK")

    # Test 2: fitness
    assert fitness("HELLO WORLD") == 11
    assert fitness("HELLO WORLX") == 10
    assert fitness("XXXXXXXXXXX") == 0
    print("fitness: OK")

    # Test 3: pick_parent
    pop = ["XXXXXXXXXXX", "XXXXXXXXXXX", "HELLO WORLD"]
    assert pick_parent(pop) == "HELLO WORLD", "pick_parent should return the fittest of the 3"
    print("pick_parent: OK")

    # Test 4: crossover
    assert crossover("AAAAAAAAAAA", "BBBBBBBBBBB") == "AAAAABBBBBB"
    print("crossover: OK")

    # Test 5: mutate
    assert mutate("HELLO WORLD", rate=0) == "HELLO WORLD", "with rate 0 nothing should change"
    m = mutate("HELLO WORLD", rate=1)
    assert len(m) == len(TARGET), "mutate changed the length"
    for c in m:
        assert c in CHARS, "mutate used a character not in CHARS"
    print("mutate: OK")

    print("\nAll tests passed! Now uncomment main() below and run again.")

    main()