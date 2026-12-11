import math
import random


class Node:
    def __init__(self, game, state, parent=None, move=None):
        self.state, self.parent, self.move = state, parent, move
        self.children = []
        self.untried = [] if game.is_terminal(state) else list(game.actions(state))
        self.wins = 0  # won by the player who made the move leading to this node
        self.playouts = 0


def ucb1(node, c=math.sqrt(2)):
    exploitation = node.wins / node.playouts
    exploration = c * math.sqrt(math.log(node.parent.playouts) / node.playouts)
    return exploitation + exploration


def monte_carlo_tree_search(game, state, iterations):
    root = Node(game, state)
    for _ in range(iterations):
        # Selection
        node = root
        while not node.untried and node.children:
            node = max(node.children, key=ucb1)
        # Expansion
        if node.untried:
            move = node.untried.pop()
            child = Node(game, game.result(node.state, move), node, move)
            node.children.append(child)
            node = node.children[-1]
        # Simulation, with a random playout policy
        state = node.state
        while not game.is_terminal(state):
            state = game.result(state, random.choice(list(game.actions(state))))
        winner = game.winner(state)  # None for a draw
        # Backpropagation
        while node is not None:
            node.playouts += 1
            if node.parent is not None and game.player(node.parent.state) == winner:
                node.wins += 1
            node = node.parent
    return max(root.children, key=lambda child: child.playouts).move
