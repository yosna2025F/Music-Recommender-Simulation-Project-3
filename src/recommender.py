from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass
import csv
from pathlib import Path

@dataclass
class Song:
    """Represents a song with audio features and metadata."""
    id: int
    title: str
    artist: str
    genre: str
    mood: str
    energy: float
    tempo_bpm: float
    valence: float
    danceability: float
    acousticness: float

@dataclass
class UserProfile:
    """Represents a user's taste preferences and scoring parameters."""
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    likes_acoustic: bool

class Recommender:
    """OOP wrapper for scoring and recommending songs to a user."""
    def __init__(self, songs: List[Song]):
        self.songs = songs

    def recommend(self, user: UserProfile, k: int = 5) -> List[Song]:
        # TODO: Implement recommendation logic
        return self.songs[:k]

    def explain_recommendation(self, user: UserProfile, song: Song) -> str:
        # TODO: Implement explanation logic
        return "Explanation placeholder"

def load_songs(csv_path: str) -> List[Dict]:
    """Load songs from CSV, parsing numeric fields and handling errors."""

    songs: List[Dict] = []
    path = Path(csv_path)

    if not path.exists():
        # Basic error handling for missing file
        raise FileNotFoundError(f"Songs file not found: {csv_path}")

    # Expected numeric fields and their target types
    numeric_fields = {
        "id": int,
        "energy": float,
        "tempo_bpm": int,
        "valence": float,
        "danceability": float,
        "acousticness": float,
    }

    with path.open(newline='', encoding='utf-8') as fh:
        reader = csv.DictReader(fh)
        for lineno, row in enumerate(reader, start=2):
            if not row:
                continue

            song: Dict = {}
            skip_row = False

            # Copy string fields as-is (strip whitespace)
            for key, val in row.items():
                if val is None:
                    row[key] = ""
                else:
                    row[key] = val.strip()

            # Convert numeric fields, with error handling per-row
            for field, conv in numeric_fields.items():
                raw = row.get(field)
                if raw is None or raw == "":
                    print(f"Warning: missing '{field}' on line {lineno}; skipping row")
                    skip_row = True
                    break
                try:
                    song[field] = conv(raw)
                except ValueError:
                    print(f"Warning: invalid value for '{field}' on line {lineno}: '{raw}'; skipping row")
                    skip_row = True
                    break

            if skip_row:
                continue

            # Copy remaining expected text fields
            text_fields = ["title", "artist", "genre", "mood"]
            for t in text_fields:
                song[t] = row.get(t, "")

            # Keep any extra columns as strings (optional)
            for k, v in row.items():
                if k in song:
                    continue
                song[k] = v

            songs.append(song)

    return songs

def score_song(user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
    """Score a song against user preferences, returning (score, reasons list)."""
    score: float = 0.0
    reasons: List[str] = []
    
    # ============================================================================
    # STAGE 1: HARD REJECTS (Immediate disqualification)
    # ============================================================================
    
    # Check max_energy constraint
    max_energy = user_prefs.get("max_energy", 1.0)
    if song.get("energy", 0.0) > max_energy:
        return (float('-inf'), [f"Rejected: energy {song.get('energy'):.2f} exceeds max {max_energy}"])
    
    # Check dislike_genres constraint
    dislike_genres = user_prefs.get("dislike_genres", [])
    if song.get("genre") in dislike_genres:
        return (float('-inf'), [f"Rejected: genre '{song.get('genre')}' is in dislike list"])
    
    # ============================================================================
    # STAGE 2: CATEGORICAL FEATURES (Genre and Mood)
    # ============================================================================
    
    # Genre scoring
    favorite_genres = user_prefs.get("favorite_genres", [])
    genre_similarity = user_prefs.get("genre_similarity", {})
    song_genre = song.get("genre", "")
    
    genre_match = False
    if song_genre in favorite_genres:
        score += 3.0
        reasons.append(f"Genre exact match: '{song_genre}' (+3.0)")
        genre_match = True
    else:
        for fav in favorite_genres:
            if song_genre in genre_similarity.get(fav, []):
                score += 1.5
                reasons.append(f"Genre similar: '{song_genre}' is similar to '{fav}' (+1.5)")
                genre_match = True
                break

    if favorite_genres and not genre_match:
        base_genre_penalty = user_prefs.get("genre_penalty", 0.4)
        scale = max(1.0, 2.0 / len(favorite_genres))
        penalty = round(base_genre_penalty * scale, 2)
        score -= penalty
        reasons.append(f"Genre mismatch: '{song_genre}' is not preferred or similar (-{penalty:.2f})")

    # Mood scoring
    favorite_mood = user_prefs.get("favorite_mood", "")
    song_mood = song.get("mood", "")

    if song_mood == favorite_mood and favorite_mood:
        score += 2.0
        reasons.append(f"Mood exact match: '{song_mood}' (+2.0)")
    elif favorite_mood:
        mood_penalty = user_prefs.get("mood_penalty", 0.4)
        score -= mood_penalty
        reasons.append(f"Mood mismatch: '{song_mood}' != '{favorite_mood}' (-{mood_penalty:.2f})")
    
    # ============================================================================
    # STAGE 3: NUMERICAL FEATURES (Distance-based scoring with tolerance bands)
    # ============================================================================
    
    # Helper function for distance-based scoring
    def score_numerical_feature(
        feature_name: str,
        song_value: float,
        target: float,
        tolerance: float,
        max_points: float
    ) -> Tuple[float, Optional[str]]:
        """Score a numerical feature using distance-based formula with tolerance band."""
        distance = abs(target - song_value)
        
        if tolerance <= 0.0:
            if distance == 0.0:
                points = max_points
                reason = f"{feature_name}: {song_value:.2f} (target {target:.2f}, exact match) (+{points:.2f})"
                return (points, reason)
            reason = f"{feature_name}: {song_value:.2f} (target {target:.2f}, exact match required) — outside tolerance"
            return (0.0, reason)

        if distance > tolerance:
            # Outside tolerance: no points, but still explain why
            reason = f"{feature_name}: {song_value:.2f} (target {target:.2f}, tol ±{tolerance}) — outside tolerance"
            return (0.0, reason)
        
        # Award points proportional to closeness
        points = max_points * (1.0 - distance / (2.0 * tolerance))
        points = max(0.0, points)  # Clamp to non-negative
        
        reason = f"{feature_name}: {song_value:.2f} (target {target:.2f}, tol ±{tolerance}) (+{points:.2f})"
        return (points, reason)
    
    # Energy scoring (0 to +2.5 points)
    target_energy = user_prefs.get("target_energy", 0.5)
    energy_tolerance = user_prefs.get("energy_tolerance", 0.25)
    energy_pts, energy_reason = score_numerical_feature(
        "Energy",
        song.get("energy", 0.5),
        target_energy,
        energy_tolerance,
        2.5
    )
    score += energy_pts
    if energy_reason:
        reasons.append(energy_reason)
    
    # Tempo scoring (0 to +1.5 points)
    target_tempo = user_prefs.get("target_tempo_bpm", 100)
    tempo_tolerance = user_prefs.get("tempo_tolerance", 20)
    tempo_pts, tempo_reason = score_numerical_feature(
        "Tempo",
        song.get("tempo_bpm", 100),
        target_tempo,
        tempo_tolerance,
        1.5
    )
    score += tempo_pts
    if tempo_reason:
        reasons.append(tempo_reason)
    
    # Danceability scoring (0 to +1.0 point)
    target_dance = user_prefs.get("target_danceability", 0.6)
    dance_tolerance = user_prefs.get("dance_tolerance", 0.15)
    dance_pts, dance_reason = score_numerical_feature(
        "Danceability",
        song.get("danceability", 0.6),
        target_dance,
        dance_tolerance,
        1.0
    )
    score += dance_pts
    if dance_reason:
        reasons.append(dance_reason)
    
    # Acousticness scoring (0 to +1.0 point)
    target_acoust = user_prefs.get("target_acousticness", 0.7)
    acoust_tolerance = user_prefs.get("acoust_tolerance", 0.2)
    acoust_pts, acoust_reason = score_numerical_feature(
        "Acousticness",
        song.get("acousticness", 0.7),
        target_acoust,
        acoust_tolerance,
        1.0
    )
    score += acoust_pts
    if acoust_reason:
        reasons.append(acoust_reason)
    
    return (score, reasons)

def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, str]]:
    """Score all songs, filter rejects, sort by score, and return top k recommendations."""
    
    # Step 1: Score every song and collect results
    scored_results = []
    for song in songs:
        score, reasons = score_song(user_prefs, song)
        
        # Skip hard rejects (score = -inf)
        if score == float('-inf'):
            continue
        
        # Join reasons into a single explanation string
        explanation = " | ".join(reasons)
        
        # Append (song, score, explanation) tuple
        scored_results.append((song, score, explanation))
    
    # Step 2: Sort by score (highest first) using sorted()
    # sorted() is preferred over .sort() because:
    # - It doesn't mutate the original list (functional style)
    # - It returns a new list, making it reusable
    # - It's more readable: "return sorted results" vs "sort in-place then return"
    ranked = sorted(scored_results, key=lambda x: x[1], reverse=True)
    
    # Step 3: Return top k songs
    return ranked[:k]
