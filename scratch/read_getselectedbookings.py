with open('src/main/resources/templates/client/khach-hang-dat-lich.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('function getSelectedBookings')
if idx != -1:
    print(text[idx:idx+1200])
