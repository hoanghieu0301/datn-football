with open("src/main/resources/templates/client/khach-hang-index.html", "r", encoding="utf-8") as f:
    text = f.read()

idx_form = text.find('<form id="heroSearchForm"')
idx_end_form = text.find('</form>', idx_form) + len('</form>')

print("Current form markup:")
print(text[idx_form:idx_end_form])
