# Practical 16: Semantic network and forward chaining
facts = {("is_a", "dog", "animal"), ("has", "dog", "four_legs")}
rules = [(("is_a", "X", "animal"), ("can", "X", "breathe"))]
changed = True
while changed:
    changed = False
    for premise, conclusion in rules:
        for fact in list(facts):
            if fact[0] == premise[0] and fact[2] == premise[2]:
                new_fact = (conclusion[0], fact[1], conclusion[2])
                if new_fact not in facts:
                    facts.add(new_fact)
                    changed = True
print("Semantic network facts:")
for fact in sorted(facts):
    print(fact)
