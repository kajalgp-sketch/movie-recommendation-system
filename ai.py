import requests

api_key = "a9c430079fdf53032c761f30e758684c"

genres = {
    "action": 28,
    "comedy": 35,
    "drama": 18,
    "horror": 27,
    "romance": 10749,
    "thriller": 53,
    "sci-fi": 878,
    "animation": 16
}

def recommend_by_genre(genre_name):
    
    genre_name = genre_name.lower()
    
    if genre_name not in genres:
        print(" Genre not found. Try: action, comedy, drama, horror, romance, thriller, sci-fi, animation")
        return
    
    genre_id = genres[genre_name]

    url = f"https://api.themoviedb.org/3/discover/movie?api_key={api_key}&with_genres={genre_id}"

    response = requests.get(url)

    if response.status_code != 200:
        print(" API Error")
        return

    data = response.json()

    print(f"\n🎬 Top {genre_name.capitalize()} Movies:\n")

    for movie in data['results'][:10]:
        print("👉", movie['title'])

genre = input("Enter genre (action, comedy, drama, horror, romance, thriller, sci-fi, animation): ")




recommend_by_genre(genre)
