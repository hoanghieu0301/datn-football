with open("scratch/final_refactored_template.html", "r", encoding="utf-8") as f:
    text = f.read()

# Check open/close tags
tags = ["html", "head", "body", "script", "style"]
for t in tags:
    open_c = text.count(f"<{t}")
    close_c = text.count(f"</{t}>")
    print(f"Tag <{t}>: open={open_c}, close={close_c}")

# Check div balance
div_open = text.count("<div")
div_close = text.count("</div")
print(f"<div>: open={div_open}, close={div_close}")
