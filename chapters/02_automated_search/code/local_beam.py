import heapq


def local_beam_search(problem, k, iterations):
    beam = [problem.random_state() for _ in range(k)]
    for _ in range(iterations):
        successors = [child for state in beam
                      for child in problem.neighbours(state)]
        for child in successors:
            if problem.is_goal(child):
                return child
        # The best k successors of the whole pool form the next beam
        beam = heapq.nlargest(k, successors, key=problem.value)
    return max(beam, key=problem.value)
