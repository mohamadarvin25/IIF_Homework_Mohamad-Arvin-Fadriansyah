from flask import Flask, render_template, jsonify

app = Flask(__name__)

# Sample data
COUNTRIES = {
    "id1": "Indonesia",
    "id2": "Malaysia",
    "id3": "Singapore"
}

PROVINCES = {
    "id1": [  # Indonesia
        {"id": "id1-1", "name": "Jawa Barat"},
        {"id": "id1-2", "name": "Jawa Tengah"},
        {"id": "id1-3", "name": "DKI Jakarta"},
    ],
    "id2": [  # Malaysia
        {"id": "id2-1", "name": "Selangor"},
        {"id": "id2-2", "name": "Kuala Lumpur"},
    ],
    "id3": [  # Singapore
        {"id": "id3-1", "name": "Central Region"},
        {"id": "id3-2", "name": "East Region"},
    ],
}

CITIES = {
    "id1-1": [  # Jawa Barat
        {"id": "id1-1-1", "name": "Bandung"},
        {"id": "id1-1-2", "name": "Bogor"},
    ],
    "id1-2": [  # Jawa Tengah
        {"id": "id1-2-1", "name": "Semarang"},
        {"id": "id1-2-2", "name": "Surakarta"},
    ],
    "id1-3": [  # DKI Jakarta
        {"id": "id1-3-1", "name": "Jakarta Pusat"},
        {"id": "id1-3-2", "name": "Jakarta Selatan"},
    ],
    "id2-1": [
        {"id": "id2-1-1", "name": "Shah Alam"},
        {"id": "id2-1-2", "name": "Petaling Jaya"},
    ],
    "id2-2": [
        {"id": "id2-2-1", "name": "Bukit Bintang"},
        {"id": "id2-2-2", "name": "KLCC"},
    ],
    "id3-1": [
        {"id": "id3-1-1", "name": "Boat Quay"},
        {"id": "id3-1-2", "name": "Clarke Quay"},
    ],
    "id3-2": [
        {"id": "id3-2-1", "name": "Pasir Ris"},
        {"id": "id3-2-2", "name": "Tampines"},
    ],
}


@app.route("/")
def index():
    # Pass country list to template
    return render_template("index.html", countries=COUNTRIES)


@app.route("/provinces/<country_id>")
def provinces(country_id):
    # Return list of provinces for given country_id
    return jsonify(PROVINCES.get(country_id, []))


@app.route("/cities/<province_id>")
def cities(province_id):
    # Return list of cities for given province_id
    return jsonify(CITIES.get(province_id, []))


if __name__ == "__main__":
    app.run(debug=True)
