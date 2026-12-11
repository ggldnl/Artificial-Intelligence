def minimax(game, state):
    if game.is_terminal(state):
        return game.utility(state)
    values = [minimax(game, game.result(state, action))
              for action in game.actions(state)]
    return max(values) if game.player(state) == "MAX" else min(values)


def minimax_decision(game, state):
    # The move of MAX that leads to the child with the highest minimax value
    def value(action):
        return minimax(game, game.result(state, action))

    return max(game.actions(state), key=value)
