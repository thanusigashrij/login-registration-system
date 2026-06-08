from flask import Flask, request, jsonify, render_template
from sqlalchemy import create_engine, text

app = Flask(__name__)

# ---------------- DATABASE ----------------
engine = create_engine(
    "postgresql+psycopg2://postgres:w1e2l3come123@localhost/my_database"
)

# ---------------- LOGIN (START PAGE) ----------------
@app.route('/')
@app.route('/login')
def login_page():
    return render_template("login.html")


# ---------------- REGISTER PAGE ----------------
@app.route('/register-page')
def register_page():
    return render_template("index.html")


# ---------------- REGISTER API ----------------
@app.route('/register', methods=['POST'])
def register():
    data = request.json

    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"message": "Username and password required"}), 400

    with engine.connect() as conn:

        result = conn.execute(
            text("SELECT * FROM users WHERE username = :username"),
            {"username": username}
        )

        if result.fetchone():
            return jsonify({"message": "User already exists"}), 409

        conn.execute(
            text("""
                INSERT INTO users (username, password)
                VALUES (:username, :password)
            """),
            {
                "username": username,
                "password": password
            }
        )

        conn.commit()

    return jsonify({"message": "User registered successfully"})


# ---------------- LOGIN CHECK ----------------
@app.route('/login-check', methods=['POST'])
def login_check():
    data = request.json

    username = data.get("username")
    password = data.get("password")

    with engine.connect() as conn:

        result = conn.execute(
            text("SELECT * FROM users WHERE username = :username"),
            {"username": username}
        )

        user = result.fetchone()

    if not user:
        return jsonify({
            "status": "fail",
            "message": "Invalid User ID"
        })

    if user.password != password:
        return jsonify({
            "status": "fail",
            "message": "Login info incorrect"
        })

    return jsonify({
        "status": "success",
        "redirect": "/success"
    })


# ---------------- SUCCESS PAGE ----------------
@app.route('/success')
def success():
    return render_template("success.html")


# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)