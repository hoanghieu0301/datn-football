with open("scratch/test_out.html", "r", encoding="utf-8") as f:
    text = f.read()

idx_uwd = text.find("function updateWeekDays()")
print(f"idx_uwd: {idx_uwd}")
print(text[idx_uwd:idx_uwd+600])
