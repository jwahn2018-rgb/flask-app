from flask import Flask, render_template, request, redirect
import pymysql

app = Flask(__name__)

# --------------------------------------------
# MySQL 데이터베이스 연결 설정
# --------------------------------------------
db = {
    'host': 'mysql',        # mysql 서버 주소
    'user': 'flaskuser',
    'password': '123456',
    'database': 'flaskdb',
    'charset': 'utf8mb4'
}

# --------------------------------------------
# 1) 회원 목록 페이지
# --------------------------------------------
@app.route('/')
def index():
    conn = pymysql.connect(**db, cursorclass=pymysql.cursors.DictCursor)
    cur = conn.cursor()
    cur.execute("SELECT * FROM members")
    rows = cur.fetchall()
    conn.close()
    return render_template('index.html', members=rows)

# --------------------------------------------
# 2) 회원 추가
# --------------------------------------------
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        city = request.form['city']

        conn = pymysql.connect(**db)
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO members (name, email, city) VALUES (%s, %s, %s)",
            (name, email, city)
        )
        conn.commit()
        conn.close()
        return redirect('/')

    return render_template('add.html')

# --------------------------------------------
# 3) 회원 수정
# --------------------------------------------
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = pymysql.connect(**db, cursorclass=pymysql.cursors.DictCursor)
    cur = conn.cursor()

    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        city = request.form['city']

        cur.execute(
            "UPDATE members SET name=%s, email=%s, city=%s WHERE id=%s",
            (name, email, city, id)
        )
        conn.commit()
        conn.close()
        return redirect('/')

    cur.execute("SELECT * FROM members WHERE id=%s", (id,))
    member = cur.fetchone()
    conn.close()
    return render_template('edit.html', member=member)

# --------------------------------------------
# 4) 회원 삭제
# --------------------------------------------
@app.route('/delete/<int:id>')
def delete(id):
    conn = pymysql.connect(**db)
    cur = conn.cursor()
    cur.execute("DELETE FROM members WHERE id=%s", (id,))
    conn.commit()
    conn.close()
    return redirect('/')

# --------------------------------------------
# Flask 실행
# --------------------------------------------
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)