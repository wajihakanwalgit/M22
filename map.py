from flask import Flask, render_template, request
from geopy.geocoders import Nominatim
import folium
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    map_file = None

    if request.method == "POST":
        location = request.form["location"]

        geolocator = Nominatim(user_agent="flask_location_map")
        place = geolocator.geocode(location)

        if place:
            latitude = place.latitude
            longitude = place.longitude

            my_map = folium.Map(
                location=[latitude, longitude],
                zoom_start=13
            )

            folium.Marker(
                [latitude, longitude],
                popup=location
            ).add_to(my_map)

            if not os.path.exists("templates"):
                os.makedirs("templates")

            map_file = "map.html"
            my_map.save(f"templates/{map_file}")

    return render_template("index.html", map_file=map_file)

if __name__ == "__main__":
    app.run(debug=True)