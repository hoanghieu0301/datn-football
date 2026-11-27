with open("src/main/resources/templates/list/quan-ly-san-bong3.html", "r", encoding="utf-8") as f:
    lines = f.readlines()

print(f"Total lines in quan-ly-san-bong3.html: {len(lines)}")
# Check around line 1822
start = max(0, 1822 - 30)
end = min(len(lines), 1822 + 30)
for i in range(start, end):
    print(f"{i+1}: {lines[i]}", end="")
