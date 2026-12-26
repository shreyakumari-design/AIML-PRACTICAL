# Practical 23: Tic-Tac-Toe Minimax agent
def winner(b):
    lines = [b[0:3], b[3:6], b[6:9], b[0::3], b[1::3], b[2::3],
             b[0::4], b[2:7:2]]
    for line in lines:
        if line[0] != " " and line.count(line[0]) == 3:
            return line[0]
    return None
def minimax(b, player):
    w = winner(b)
    if w == "O": return 1
    if w == "X": return -1
    if " " not in b: return 0
    scores = []
    for i in range(9):
        if b[i] == " ":
            b[i] = player
            scores.append(minimax(b, "X" if player == "O" else "O"))
            b[i] = " "
    return max(scores) if player == "O" else min(scores)
board = list("         ")
best_move, best_score = None, -999
for i in range(9):
    if board[i] == " ":
        board[i] = "O"
        score = minimax(board, "X")
        board[i] = " "
        if score > best_score: best_move, best_score = i, score
print("Board positions are 1 to 9:")
print("Best move for O:", best_move + 1)
