def ida_star_search(problem):
    def search(path, g, bound):
        state = path[-1]
        f = g + problem.h(state)
        if f > bound:
            return f, None  # pruned, f is a candidate for the next bound
        if problem.is_goal(state):
            return f, path
        next_bound = float("inf")
        for child, step in problem.successors(state):
            if child not in path:
                child_bound, result = search(path + [child], g + step, bound)
                if result:
                    return child_bound, result
                next_bound = min(next_bound, child_bound)
        return next_bound, None

    bound = problem.h(problem.start)
    while bound < float("inf"):
        bound, result = search([problem.start], 0, bound)
        if result:
            return result
    return None
