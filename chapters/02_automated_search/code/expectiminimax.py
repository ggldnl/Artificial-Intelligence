def expectiminimax(game, state):
    if game.is_terminal(state):
        return game.utility(state)
    if game.player(state) == "CHANCE":
        return sum(probability * expectiminimax(game, game.result(state, outcome))
                   for outcome, probability in game.outcomes(state))
    values = [expectiminimax(game, game.result(state, action))
              for action in game.actions(state)]
    return max(values) if game.player(state) == "MAX" else min(values)
