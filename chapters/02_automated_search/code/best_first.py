import heapq


def best_first_search(problem, f):
    # Priority queue of (f, g, path), where f is computed from g and the state
    frontier = [(f(0, problem.start), 0, [problem.start])]
    best_g = {problem.start: 0}  # cheapest path cost found so far for each state
    while frontier:
        _, g, path = heapq.heappop(frontier)
        state = path[-1]
        if problem.is_goal(state):
            return path
        for child, step in problem.successors(state):
            child_g = g + step
            if child_g < best_g.get(child, float("inf")):
                best_g[child] = child_g
                entry = (f(child_g, child), child_g, path + [child])
                heapq.heappush(frontier, entry)
    return None


def uniform_cost_search(problem):
    return best_first_search(problem, lambda g, state: g)
