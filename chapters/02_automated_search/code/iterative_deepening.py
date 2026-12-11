from itertools import count


def depth_limited_search(problem, limit, path=None):
    path = path or [problem.start]
    state = path[-1]
    if problem.is_goal(state):
        return path
    if limit == 0:
        return None  # the depth limit is reached
    for child, _ in problem.successors(state):
        if child not in path:
            result = depth_limited_search(problem, limit - 1, path + [child])
            if result:
                return result
    return None


def iterative_deepening_search(problem):
    for limit in count(1):  # never ends if there is no solution
        result = depth_limited_search(problem, limit)
        if result:
            return result
