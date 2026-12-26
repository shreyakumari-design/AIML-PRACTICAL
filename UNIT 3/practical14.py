# Practical 14: University course advisory
courses = {
    "AI": {"ai", "python", "math"},
    "Data Science": {"python", "statistics", "data"},
    "Cyber Security": {"networking", "security", "linux"},
    "Web Development": {"html", "css", "javascript"}
}
interests = set(x.strip().lower() for x in input("Enter interests/skills (comma separated): ").split(","))
scores = {name: len(interests & skills) for name, skills in courses.items()}
best = max(scores.values())
print("Recommended courses:")
for name, score in scores.items():
    if score == best and score > 0:
        print(name, "- matching skills:", score)
if best == 0:
    print("No exact match. Explore all courses.")