# Practical 13: Blocks World state validation
state = {"A": "table", "B": "A", "C": "table"}
clear = {block for block in state if block not in state.values()}
print("Blocks:", list(state))
print("On relationships:", state)
print("Clear blocks:", sorted(clear))
valid = len(set(state)) == len(state) and all(v == "table" or v in state for v in state.values())
print("State valid:", valid)