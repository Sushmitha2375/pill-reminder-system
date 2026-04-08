from flask import Flask, render_template, request, redirect
from datetime import datetime
import threading
import time
import os   #  for sound
from plyer import notification
import webbrowser


app = Flask(__name__)

medicines = []

mode = "single"

# Reminder Function

def reminder():
    reminded = []   # prevents repeat alert

    while True:
        now = datetime.now().strftime("%H:%M")

        for med in medicines:
            if med not in reminded and now == med["time"]:

                #  Notification
                notification.notify(
                    title="Pill Reminder",
                    message=f"Time to take {med['name']}",
                    timeout=10
                )

                # SOUND (BEST METHOD)
                os.system("start alarm.mp3")

                reminded.append(med)

        time.sleep(20)

# Run reminder in background
threading.Thread(target=reminder, daemon=True).start()


# Routes

@app.route("/", methods=["GET", "POST"])
def home():
    global mode

    if request.method == "POST":

        mode = request.form["mode"]
        name = request.form["name"]
        time_input = request.form["time"]

        # t Single → replace old
        if mode == "single":
            medicines.clear()

        medicines.append({"name": name, "time": time_input})

        return redirect("/")

    return render_template("index.html", meds=medicines, mode=mode)


if __name__ == "__main__":
    webbrowser.open("http://127.0.0.1:5000")
    app.run(debug=False)