import math
import random
from itertools import count


def simulated_annealing(problem, schedule):
    # schedule(t) is the temperature at step t, for example 100 * 0.99**t, 0 to stop
    current = problem.start
    for t in count(1):
        temperature = schedule(t)
        if temperature <= 0:
            return current
        candidate = random.choice(problem.neighbours(current))
        delta = problem.value(candidate) - problem.value(current)
        # Accept a better state, or a worse one with probability e^(delta / T)
        if delta > 0 or random.random() < math.exp(delta / temperature):
            current = candidate
