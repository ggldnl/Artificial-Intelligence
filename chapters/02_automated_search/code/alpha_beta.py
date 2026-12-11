import math


def alpha_beta(game, state, alpha=-math.inf, beta=math.inf):
    if game.is_terminal(state):
        return game.utility(state)
    if game.player(state) == "MAX":
        value = -math.inf
        for action in game.actions(state):
            child = game.result(state, action)
            value = max(value, alpha_beta(game, child, alpha, beta))
            alpha = max(alpha, value)
            if alpha >= beta:
                break  # MIN will never let the game reach this state
        return value
    value = math.inf
    for action in game.actions(state):
        child = game.result(state, action)
        value = min(value, alpha_beta(game, child, alpha, beta))
        beta = min(beta, value)
        if alpha >= beta:
            break  # MAX will never let the game reach this state
    return value
