def hill_climbing(problem):
    current = problem.start
    while True:
        best = max(problem.neighbours(current), key=problem.value)
        if problem.value(best) <= problem.value(current):
            return current  # no neighbour is better: a local maximum
        current = best
