from flask import Flask, render_template

app = Flask(__name__)

@app.route("/profile")
def profile():
    user_name = "Rumana"
    user_age = 19
    fav_languages = ["Python", "Java", "C++"]
    return render_template(
        "profile.html",
        name=user_name,
        age=user_age,
        languages=fav_languages
    )

if __name__ == "__main__":
    app.run(debug=True)
    