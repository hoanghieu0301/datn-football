with open("scratch/final_refactored_template.html", "r", encoding="utf-8") as f:
    text = f.read()

idx = text.find("function updateWeekDays")
print(f"idx: {idx}")
if idx != -1:
    print(text[idx:idx+300])
