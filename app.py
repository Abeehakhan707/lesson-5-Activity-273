
from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/track", methods=["POST"])
def track_water():
    name = request.form.get("name", "").strip()

    try:
        goal = int(request.form.get("goal", 0))
        glasses = int(request.form.get("glasses", 0))

        if not name or goal < 1 or glasses < 0:
            raise ValueError

    except ValueError:
        return render_template(
            "index.html",
            error="Please enter a valid name, a goal above zero, and a non-negative number of glasses."
        )

    remaining = max(goal - glasses, 0)
    progress = min(round((glasses / goal) * 100), 100)
    progress_degrees = progress * 3.6
    glass_slots = list(range(min(goal, 12)))

    if glasses >= goal:
        message = "Amazing work! You reached your daily water goal. Your hydration team is celebrating!"
        status = "Goal completed"
    elif progress >= 50:
        message = "You're doing great! Keep going and stay hydrated!"
        status = "Goal in progress"
    else:
        message = "Your little hydration friends are cheering you on. Keep going!"
        status = "Goal not completed"

    return render_template(
        "index.html",
        name=name,
        goal=goal,
        glasses=glasses,
        remaining=remaining,
        progress=progress,
        progress_degrees=progress_degrees,
        glass_slots=glass_slots,
        message=message,
        status=status
    )


if __name__ == "__main__":
    app.run(debug=True)
