"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

from recommender import load_songs, recommend_songs


def main() -> None:
    songs = load_songs("data/songs.csv") 
    print(f"Loaded songs: {len(songs)}")

    # ------------------------------------------------------------------
    # Example user preference profiles (pick one to test)
    # Each profile includes all fields used by the scoring algorithm:
    # - favorite_genres (list), favorite_mood (str)
    # - target values + tolerances for energy, tempo_bpm, danceability, acousticness
    # - max_energy (hard limit), dislike_genres (list), genre_similarity (dict)
    # ------------------------------------------------------------------

    HIGH_ENERGY_POP = {
        "favorite_genres": ["pop", "indie pop"],
        "favorite_mood": "energetic",
        "target_energy": 0.85,
        "energy_tolerance": 0.15,
        "target_tempo_bpm": 120,
        "tempo_tolerance": 20,
        "target_danceability": 0.80,
        "dance_tolerance": 0.15,
        "target_acousticness": 0.10,
        "acoust_tolerance": 0.10,
        "max_energy": 1.0,
        "dislike_genres": ["ambient", "classical"],
        "genre_similarity": {"pop": ["indie pop", "synthwave"]}
    }

    CHILL_LOFI = {
        "favorite_genres": ["lofi", "ambient"],
        "favorite_mood": "chill",
        "target_energy": 0.35,
        "energy_tolerance": 0.20,
        "target_tempo_bpm": 80,
        "tempo_tolerance": 15,
        "target_danceability": 0.55,
        "dance_tolerance": 0.15,
        "target_acousticness": 0.80,
        "acoust_tolerance": 0.20,
        "max_energy": 0.75,
        "dislike_genres": ["metal", "hardcore"],
        "genre_similarity": {"lofi": ["ambient", "classical"]}
    }

    DEEP_INTENSE_ROCK = {
        "favorite_genres": ["rock", "metal"],
        "favorite_mood": "intense",
        "target_energy": 0.90,
        "energy_tolerance": 0.10,
        "target_tempo_bpm": 140,
        "tempo_tolerance": 30,
        "target_danceability": 0.60,
        "dance_tolerance": 0.20,
        "target_acousticness": 0.10,
        "acoust_tolerance": 0.10,
        "max_energy": 1.0,
        "dislike_genres": ["lofi", "ambient"],
        "genre_similarity": {"rock": ["metal", "punk"]}
    }

    # ------------------------------------------------------------------
    # ADVERSARIAL/EDGE-CASE PROFILES FOR TESTING
    # ------------------------------------------------------------------

    TRAPPED_BY_LIMITS = {
        "favorite_genres": ["electronic", "synthwave"],
        "favorite_mood": "energetic",
        "target_energy": 0.85,
        "energy_tolerance": 0.02,
        "target_tempo_bpm": 130,
        "tempo_tolerance": 5,
        "target_danceability": 0.75,
        "dance_tolerance": 0.02,
        "target_acousticness": 0.12,
        "acoust_tolerance": 0.01,
        "max_energy": 0.80,
        "dislike_genres": [],
        "genre_similarity": {"electronic": ["synthwave", "ambient"]}
    }

    GENRE_SELF_CONTRADICTION = {
        "favorite_genres": ["lofi"],
        "favorite_mood": "chill",
        "target_energy": 0.30,
        "energy_tolerance": 0.10,
        "target_tempo_bpm": 75,
        "tempo_tolerance": 10,
        "target_danceability": 0.60,
        "dance_tolerance": 0.15,
        "target_acousticness": 0.80,
        "acoust_tolerance": 0.15,
        "max_energy": 0.50,
        "dislike_genres": ["lofi", "ambient"],
        "genre_similarity": {}
    }

    PERFECTIONIST_IMPOSSIBLE = {
        "favorite_genres": ["pop"],
        "favorite_mood": "energetic",
        "target_energy": 0.75,
        "energy_tolerance": 0.0,
        "target_tempo_bpm": 120,
        "tempo_tolerance": 0,
        "target_danceability": 0.80,
        "dance_tolerance": 0.0,
        "target_acousticness": 0.20,
        "acoust_tolerance": 0.0,
        "max_energy": 1.0,
        "dislike_genres": [],
        "genre_similarity": {}
    }

    SEVERE_MUSICAL_SNOBBERY = {
        "favorite_genres": ["jazz"],
        "favorite_mood": "sophisticated",
        "target_energy": 0.45,
        "energy_tolerance": 0.08,
        "target_tempo_bpm": 95,
        "tempo_tolerance": 8,
        "target_danceability": 0.50,
        "dance_tolerance": 0.10,
        "target_acousticness": 0.85,
        "acoust_tolerance": 0.10,
        "max_energy": 0.60,
        "dislike_genres": ["pop", "electronic", "hip hop", "metal", "rock"],
        "genre_similarity": {"jazz": []}
    }

    # Choose profile to run (change this to test other profiles)
    user_prefs = SEVERE_MUSICAL_SNOBBERY

    recommendations = recommend_songs(user_prefs, songs, k=5)

    print("\nTop recommendations:\n")
    for i, rec in enumerate(recommendations, 1):
        # You decide the structure of each returned item.
        # A common pattern is: (song, score, explanation)
        song, score, explanation = rec
        print(f"{i}. {song['title']} - Score: {score:.2f}")
        print(f"   Artist: {song['artist']}")
        print(f"   Why:")
        # Split explanation by " | " to show each reason as a bullet point
        reasons = explanation.split(" | ") if explanation else []
        for reason in reasons:
            print(f"     • {reason}")
        print()


if __name__ == "__main__":
    main()
