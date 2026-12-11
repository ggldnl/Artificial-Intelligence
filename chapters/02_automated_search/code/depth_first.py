def depth_first_search(problem):
    frontier = [[problem.start]]  # LIFO stack of paths
    while frontier:
        path = frontier.pop()
        state = path[-1]
        if problem.is_goal(state):
            return path
        children = list(problem.successors(state))
        for child, _ in reversed(children):  # the leftmost child ends on top
            if child not in path:  # avoid loops along the current path
                frontier.append(path + [child])
    return None
