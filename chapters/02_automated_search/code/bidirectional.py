from collections import deque


def bidirectional_search(problem):
    # Needs a single goal state and actions that can be reversed
    parents = [{problem.start: None}, {problem.goal: None}]  # forward, backward
    frontiers = [deque([problem.start]), deque([problem.goal])]
    if problem.start == problem.goal:
        return [problem.start]
    while frontiers[0] and frontiers[1]:
        for side in (0, 1):  # one expansion forward, one backward
            state = frontiers[side].popleft()
            for child, _ in problem.successors(state):
                if child not in parents[side]:
                    parents[side][child] = state
                    if child in parents[1 - side]:  # the two frontiers meet
                        forward = path_to(parents[0], child)[::-1]
                        return forward + path_to(parents[1], child)[1:]
                    frontiers[side].append(child)
    return None


def path_to(parents, state):
    path = []
    while state is not None:
        path.append(state)
        state = parents[state]
    return path
