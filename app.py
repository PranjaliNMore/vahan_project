from flask import Flask, render_template, request, flash, redirect
from scraper import scrape_vehicle_number   # your function

app = Flask(__name__)
app.secret_key = "xyz123"   # needed for flash messages

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        vehicle_no = request.form.get("vehicle_num")

        if not vehicle_no:
            flash("Please enter a vehicle number", "danger")
            return redirect("/")

        vehicle_no = vehicle_no.upper().strip()

        data = scrape_vehicle_number(vehicle_no)

        if data is None:
            flash("Vehicle details not found in demo files", "danger")
            return redirect("/")

        return render_template("result.html", data=data)

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
