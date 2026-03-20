from flask import Flask, render_template
import csv

app = Flask(__name__)

def load_points():
    points = []

    with open("data/4-nuclear_power_plants.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter=";")

        for row in reader:
            lat = row["Latitude"]
            lng = row["Longitude"]

            if not lat or not lng:
                continue

            points.append({
                "id": int(row["Id"]),
                "name": row["Name"],
                "lat": float(lat),
                "lng": float(lng),
                "country": row["CountryCode"],
                "status": row["StatusId"],
            })

    return points



POINTS = load_points()


@app.route("/")
def index():
    return render_template("map.html", points=POINTS)


@app.route("/reactor/<int:reactor_id>")
def reactor_detail(reactor_id):
    reactor = next((p for p in POINTS if p["id"] == reactor_id), None)

    if not reactor:
        return "Not found", 404

    return render_template("detail.html", reactor=reactor)


if __name__ == "__main__":
    app.run(debug=True)