import mysql.connector

# Check MySQL connection with root / password from properties
conn = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="",
    database="lichbongda"
)
cursor = conn.cursor(dictionary=True)

cursor.execute("SELECT id, ma_hoa_don, ngay_tao, created_at FROM hoa_don ORDER BY id DESC LIMIT 5")
rows = cursor.fetchall()
print("HOA_DON:")
for r in rows:
    print(r)

cursor.execute("SELECT id, id_hoa_don, ngay_den_san, created_at FROM hoa_don_chi_tiet ORDER BY id DESC LIMIT 5")
rows2 = cursor.fetchall()
print("\nHOA_DON_CHI_TIET:")
for r in rows2:
    print(r)

conn.close()
