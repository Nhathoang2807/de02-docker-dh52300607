from flask import Flask
import pymysql

app = Flask(__name__)

def fix_vn(s):
    if not s:
        return ""
    try:
        raw = bytearray()
        for ch in s:
            try:
                raw.extend(ch.encode("cp1252"))
            except UnicodeEncodeError:
                raw.extend(ch.encode("latin1"))
        return raw.decode("utf-8")
    except Exception:
        return s

def get_users():
    conn = pymysql.connect(
        host="db",
        user="root",
        password="root",
        database="bookstore",
        charset="utf8mb4"
    )
    with conn.cursor() as cur:
        cur.execute("SELECT email, name, address, phone FROM users")
        rows = cur.fetchall()
    conn.close()
    return rows

@app.route("/")
def index():
    users = get_users()
    html = "<h2>Danh sách Users - Database: bookstore (MSSV: DH52300607)</h2>"
    html += "<table border='1' cellpadding='8' cellspacing='0'>"
    html += "<tr><th>STT</th><th>Email</th><th>Name</th><th>Address</th><th>Phone</th></tr>"
    for idx, u in enumerate(users, start=1):
        html += f"<tr><td>{idx}</td><td>{u[0]}</td><td>{fix_vn(u[1])}</td><td>{fix_vn(u[2])}</td><td>{u[3]}</td></tr>"
    html += "</table>"
    return html

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)