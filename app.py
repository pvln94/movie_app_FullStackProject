from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)


TMDB_API_KEY = '266d0b6a796242c93f36991b9522df82'


TMDB_BASE_URL = 'https://api.themoviedb.org/3'
IMAGE_BASE_URL = 'https://image.tmdb.org/t/p/w500'

@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')

@app.route('/api/trending')
def get_trending():
    """Get trending movies for the week"""
    try:
        response = requests.get(
            f'{TMDB_BASE_URL}/trending/movie/week',
            params={'api_key': TMDB_API_KEY},
            timeout=10
        )
        response.raise_for_status()
        return jsonify(response.json())
    except requests.exceptions.RequestException as e:
        return jsonify({'error': str(e), 'results': []}), 500

@app.route('/api/search')
def search_movies():
    """Search movies by query"""
    query = request.args.get('query', '')
    if not query:
        return jsonify({'results': []})
    
    try:
        response = requests.get(
            f'{TMDB_BASE_URL}/search/movie',
            params={
                'api_key': TMDB_API_KEY,
                'query': query,
                'include_adult': False
            },
            timeout=10
        )
        response.raise_for_status()
        return jsonify(response.json())
    except requests.exceptions.RequestException as e:
        return jsonify({'error': str(e), 'results': []}), 500

@app.route('/api/movie/<int:movie_id>')
def get_movie_details(movie_id):
    """Get detailed information about a specific movie"""
    try:
        response = requests.get(
            f'{TMDB_BASE_URL}/movie/{movie_id}',
            params={
                'api_key': TMDB_API_KEY,
                'append_to_response': 'credits,videos,similar'
            },
            timeout=10
        )
        response.raise_for_status()
        return jsonify(response.json())
    except requests.exceptions.RequestException as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/genres')
def get_genres():
    """Get list of all movie genres"""
    try:
        response = requests.get(
            f'{TMDB_BASE_URL}/genre/movie/list',
            params={'api_key': TMDB_API_KEY},
            timeout=10
        )
        response.raise_for_status()
        return jsonify(response.json())
    except requests.exceptions.RequestException as e:
        return jsonify({'error': str(e), 'genres': []}), 500

@app.route('/api/discover')
def discover_movies():
    """Discover movies by genre and sorting"""
    genre_id = request.args.get('genre', '')
    sort_by = request.args.get('sort_by', 'popularity.desc')
    page = request.args.get('page', 1)
    
    try:
        params = {
            'api_key': TMDB_API_KEY,
            'sort_by': sort_by,
            'page': page,
            'include_adult': False
        }
        
        if genre_id:
            params['with_genres'] = genre_id
        
        response = requests.get(
            f'{TMDB_BASE_URL}/discover/movie',
            params=params,
            timeout=10
        )
        response.raise_for_status()
        return jsonify(response.json())
    except requests.exceptions.RequestException as e:
        return jsonify({'error': str(e), 'results': []}), 500

@app.route('/api/popular')
def get_popular():
    """Get popular movies"""
    try:
        response = requests.get(
            f'{TMDB_BASE_URL}/movie/popular',
            params={'api_key': TMDB_API_KEY},
            timeout=10
        )
        response.raise_for_status()
        return jsonify(response.json())
    except requests.exceptions.RequestException as e:
        return jsonify({'error': str(e), 'results': []}), 500

@app.route('/api/top-rated')
def get_top_rated():
    """Get top rated movies"""
    try:
        response = requests.get(
            f'{TMDB_BASE_URL}/movie/top_rated',
            params={'api_key': TMDB_API_KEY},
            timeout=10
        )
        response.raise_for_status()
        return jsonify(response.json())
    except requests.exceptions.RequestException as e:
        return jsonify({'error': str(e), 'results': []}), 500

if __name__ == '__main__':
    # Check if API key is set
    if TMDB_API_KEY == 'YOUR_API_KEY_HERE':
        print("\n" + "="*70)
        print("⚠️  WARNING: Please set your TMDb API key in app.py")
        print("="*70)
        print("\n1. Go to: https://www.themoviedb.org/settings/api")
        print("2. Create a free account and request an API key")
        print("3. Replace 'YOUR_API_KEY_HERE' with your actual API key")
        print("="*70 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)