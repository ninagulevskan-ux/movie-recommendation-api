from flask import Flask, jsonify, request

app = Flask(__name__)

API_KEY = "movie123"

movies = [
    {
        "id": 1,
        "title": "Inception",
        "genre": "Sci-Fi",
        "rating": 9.0
    },
    {
        "id": 2,
        "title": "Interstellar",
        "genre": "Sci-Fi",
        "rating": 8.8
    },
    {
        "id": 3,
        "title": "The Dark Knight",
        "genre": "Action",
        "rating": 9.2
    }
]
reviews = []

# GET 1
@app.route('/movies', methods=['GET'])
def get_movies():
    return jsonify(movies)


# GET 2
@app.route('/movies/<int:id>', methods=['GET'])
def get_movie(id):

    for movie in movies:
        if movie["id"] == id:
            return jsonify(movie)

    return jsonify({"message": "Movie not found"}), 404


# GET 3
@app.route('/top-rated', methods=['GET'])
def top_rated():

    result = [m for m in movies if m["rating"] >= 9]

    return jsonify(result)


# GET 4
@app.route('/genres', methods=['GET'])
def genres():

    genres = list(set(movie["genre"] for movie in movies))

    return jsonify(genres)


# GET 5
@app.route('/search', methods=['GET'])
def search():

    title = request.args.get("title", "")

    result = [
        movie for movie in movies
        if title.lower() in movie["title"].lower()
    ]

    return jsonify(result)


# POST 1
@app.route('/movies', methods=['POST'])
def add_movie():

    if request.headers.get("API-Key") != API_KEY:
        return jsonify({"error": "Unauthorized"}), 401

    data = request.get_json()

    movie = {
        "id": len(movies) + 1,
        "title": data["title"],
        "genre": data["genre"],
        "rating": data["rating"]
    }

    movies.append(movie)

    return jsonify(movie), 201

@app.route('/reviews', methods=['POST'])
def add_review():

    data = request.get_json()

    review = {
        "movie_id": data["movie_id"],
        "user": data["user"],
        "comment": data["comment"]
    }

    reviews.append(review)

    return jsonify(review), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)