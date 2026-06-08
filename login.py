from flask import Flask, request, jsonify, render_template
from sqlalchemy import create_engine, text

app = Flask(__name__)

# ---------------- DATABASE ----------------
engine = create_engine(
    "postgresql+psycopg2://postgres:w1e2l3come123@localhost/my_database"
)

# ---------------- LOGIN PAGE ----------------
@app.route('/')
@app.route('/login')
def login_page():
    return render_template("login.html")


# ---------------- LOGIN CHECK ----------------
@app.route('/login-check', methods=['POST'])
def login_check():
    data = request.json

    username = data.get("username")
    password = data.get("password")

    with engine.connect() as conn:
        result = conn.execute(
            text(
                "SELECT * FROM users WHERE username = :username"
            ),
            {"username": username}
        )

        user = result.fetchone()

    if user and user.password == password:
        return jsonify({
            "status": "success",
            "redirect": f"/success?message=Welcome {username}"
        })

    return jsonify({
        "status": "fail",
        "redirect": "/success?message=Invalid Username or Password"
    })


# ---------------- SUCCESS PAGE ----------------
@app.route('/success')
def success():
    return render_template("success.html")


# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(port=5001, debug=True)