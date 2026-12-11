from collections import deque


def breadth_first_search(problem):
    frontier = deque([[problem.start]])  # FIFO queue of paths
    reached = {problem.start}
    while frontier:
        path = frontier.popleft()
        state = path[-1]
        if problem.is_goal(state):
            return path
        for child, _ in problem.successors(state):
            if child not in reached:
                reached.add(child)
                frontier.append(path + [child])
    return None
