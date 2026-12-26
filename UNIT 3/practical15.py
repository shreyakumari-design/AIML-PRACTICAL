# Practical 15: Simple unification and resolution illustration
def unify(x, y, substitutions=None):
    substitutions = substitutions or {}
    if x == y:
        return substitutions
    if isinstance(x, str) and x.startswith("?"):
        substitutions[x] = y
        return substitutions
    if isinstance(y, str) and y.startswith("?"):
        substitutions[y] = x
        return substitutions
    if isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y):
        for a, b in zip(x, y):
            substitutions = unify(a, b, substitutions)
            if substitutions is None:
                return None
        return substitutions
    return None

print("Unification:", unify(("likes", "?x", "mango"), ("likes", "Ravi", "mango")))
print("Resolution example:")
print("P OR Q, NOT P  =>  Q")
