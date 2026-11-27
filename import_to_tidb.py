import os
import sys
import getpass
import subprocess

def main():
    print("=" * 60)
    print("TiDB Cloud Import Tool - AloBo / DATN_FootBall")
    print("Host: gateway01.ap-northeast-1.prod.aws.tidbcloud.com:4000")
    print("User: 44vPHU44tCGEqqk.root")
    print("Database: lichbongda")
    print("=" * 60)

    sql_file = "lichbongda_tidb_import.sql"
    if not os.path.exists(sql_file):
        print(f"Lỗi: Không tìm thấy file {sql_file}")
        sys.exit(1)

    mysql_bin = r"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe"
    if not os.path.exists(mysql_bin):
        # Fallback to system PATH
        mysql_bin = "mysql"

    password = getpass.getpass("Nhập mật khẩu TiDB Cloud của bạn (nhập ẩn, gõ xong ấn Enter): ")
    if not password:
        print("Mật khẩu không được để trống!")
        sys.exit(1)

    print("\nĐang tiến hành import dữ liệu vào TiDB Cloud... Vui lòng chờ vài chục giây...")
    try:
        with open(sql_file, "rb") as f:
            proc = subprocess.run([
                mysql_bin,
                "-u", "44vPHU44tCGEqqk.root",
                "-h", "gateway01.ap-northeast-1.prod.aws.tidbcloud.com",
                "-P", "4000",
                f"-p{password}",
                "--ssl-mode=REQUIRED",
                "--default-character-set=utf8mb4",
                "lichbongda"
            ], stdin=f, capture_output=True)

        if proc.returncode == 0:
            print("\n[THÀNH CÔNG] Dữ liệu đã được import thành công 100% vào TiDB Cloud!")
        else:
            stderr_msg = proc.stderr.decode('utf-8', errors='replace')
            print(f"\n[LỖI] Import thất bại (code {proc.returncode}):")
            print(stderr_msg)
    except Exception as e:
        print(f"\nLỗi khi thực thi: {e}")

if __name__ == "__main__":
    main()
