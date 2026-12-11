def recursive_best_first_search(problem):
    def rbfs(path, g, f, limit):
        state = path[-1]
        if problem.is_goal(state):
            return path, f
        children = []  # each child is [f, g, state], f can be updated by backing up
        for child, step in problem.successors(state):
            if child not in path:
                child_g = g + step
                child_f = max(child_g + problem.h(child), f)  # pathmax
                children.append([child_f, child_g, child])
        if not children:
            return None, float("inf")
        while True:
            children.sort(key=lambda child: child[0])
            best = children[0]
            if best[0] > limit or best[0] == float("inf"):
                return None, best[0]  # back up the f of the best child
            alternative = children[1][0] if len(children) > 1 else float("inf")
            best_f, best_g, best_state = best
            result, best[0] = rbfs(path + [best_state], best_g, best_f,
                                   min(limit, alternative))
            if result:
                return result, best[0]

    return rbfs([problem.start], 0, problem.h(problem.start), float("inf"))[0]
