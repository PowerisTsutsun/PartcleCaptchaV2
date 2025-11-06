from flask import Flask, render_template, request, redirect, url_for, flash
from particle_captcha.particle_captcha import bp as captcha_bp
from particle_captcha.verify import verify_captcha


app = Flask(__name__)
app.secret_key = "change-me"

app.config.update(
    CAPTCHA_TOLERANCE=1,
    CAPTCHA_DEBUG=False,
)

# Register blueprint
app.register_blueprint(captcha_bp)

@app.route("/", methods=["GET"])
def login_form():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def do_login():
    ok, msg = verify_captcha(request.form)
    if not ok:
        flash(msg, "error")
        return redirect(url_for("login_form"))

    username = request.form.get("username", "")
    password = request.form.get("password", "")
    if username == "demo" and password == "demo123":
        flash("Welcome, demo user! 🎉", "success")
    else:
        flash("Invalid username or password.", "error")

    return redirect(url_for("login_form"))

if __name__ == "__main__":
    app.run(debug=True)
