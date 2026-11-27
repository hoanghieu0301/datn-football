path = "src/main/resources/templates/client/khach-hang-dat-lich.html"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

# Let's see where <!-- TIME SLOT MATRIX CARD --> starts and where the card ends
start_marker = "<!-- TIME SLOT MATRIX CARD -->"
start_pos = text.find(start_marker)
print(f"Start pos: {start_pos}")

# Find where </script> starts
script_pos = text.find("<script", start_pos)
print(f"Script pos: {script_pos}")

# What is between start_pos and script_pos?
print("=== BLOCK TO REPLACE ===")
print(text[start_pos:start_pos+300])
print("...")
print(text[script_pos-300:script_pos])
