from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

## GET THE LIST OF GHIBLI FILMS
@app.route('/films', methods=['GET'])
def get_films():
    ghibli_api_url = "https://ghibliapi.dev/films"
    try:
        response = requests.get(ghibli_api_url)
        response.raise_for_status()
        return jsonify(response.json())
    except requests.exceptions.RequestException as e:
        return jsonify({"error": str(e)})
    

## ADD FAV FILM
fav_films = []
@app.route('/add_fav', methods=['POST'])
def add_fav_film():
    data = request.get_json()
    if not data or 'title' not in data:
        return jsonify({"error": "Invalid input"})
    new_fav = {
        "id": len(fav_films) + 1,
        "title": data['title'],
        "rating": data["rating"] if "rating" in data else 0
    }
    fav_films.append(new_fav)
    return jsonify({"message": "Favorite film added successfully.", "film": new_fav})

## GET FAV FILMS
@app.route('/favorites', methods=['GET'])
def get_favorite_films():

    return jsonify(fav_films)


if __name__ == '__main__':
    app.run(debug=True)