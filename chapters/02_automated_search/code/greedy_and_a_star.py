from best_first import best_first_search


def greedy_best_first_search(problem):
    return best_first_search(problem, lambda g, state: problem.h(state))


def a_star_search(problem):
    return best_first_search(problem, lambda g, state: g + problem.h(state))
