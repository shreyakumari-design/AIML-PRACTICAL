# Practical 24: Alpha-Beta pruning
def minimax(values, depth, alpha, beta, maximizing, stats):
    stats[0] += 1
    if depth == 0 or isinstance(values, int):
        return values
    if maximizing:
        best = float("-inf")
        for child in values:
            best = max(best, minimax(child, depth-1, alpha, beta, False, stats))
            alpha = max(alpha, best)
            if beta <= alpha: break
        return best
    best = float("inf")
    for child in values:
        best = min(best, minimax(child, depth-1, alpha, beta, True, stats))
        beta = min(beta, best)
        if beta <= alpha: break
    return best
tree = [[3, 5], [6, 9], [1, 2], [0, -1]]
stats = [0]
print("Best value:", minimax(tree, 2, float("-inf"), float("inf"), True, stats))
print("Nodes evaluated:", stats[0])
