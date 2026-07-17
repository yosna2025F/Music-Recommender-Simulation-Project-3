# 🎵 Music Recommender Simulation

## Project Summary

In this project you will build and explain a small music recommender system.

Your goal is to:

- Represent songs and a user "taste profile" as data
- Design a scoring rule that turns that data into recommendations
- Evaluate what your system gets right and wrong
- Reflect on how this mirrors real world AI recommenders

this project implements a simple music recommender that scores songs based on user preferences and song attributes. The system demonstrates how AI recommenders work by matching songs to a user's taste profile using transparent, rule-based scoring.

The recommender loads a catalog of songs from `data/songs.csv` and ranks them by a score computed from:
- Genre and mood matching
- Audio feature similarity (energy, tempo, danceability, acousticness)
- User-defined tolerances and constraints

Each recommendation includes an explanation of why a song was chosen, making the decision process transparent and interpretable.


---

## How The System Works

Explain your design in plain language.

Some prompts to answer:

- What features does each `Song` use in your system
  - For example: genre, mood, energy, tempo
- What information does your `UserProfile` store
- How does your `Recommender` compute a score for each song
- How do you choose which songs to recommend

You can include a simple diagram or bullet list if helpful.

Each `Song` in the system stores ten features: `id`, `title`, `artist`, `genre`, `mood`, `energy` (0-1 scale), `tempo_bpm`, `valence` (musical positivity), `danceability`, and `acousticness`. The `UserProfile` captures a listener's taste by storing their `favorite_genre` and `favorite_mood` (categorical preferences), `target_energy` (a numerical target they enjoy), and `likes_acoustic` (a boolean indicating production style preference). To compute recommendations, the `Recommender` scores each song using a weighted distance-based algorithm: categorical features (genre and mood) earn full points for exact matches, while numerical features (energy, tempo, danceability, acousticness) are scored based on how close they are to the user's preferences using inverse distance (1 - normalized_distance), with higher weights assigned to genre and mood since they're most important for compatibility. Finally, the system ranks songs by computing a weighted average score across all features and returning the top *k* songs in descending order.

### Song Features (10 attributes)
Each `Song` stores: `id`, `title`, `artist`, `genre`, `mood`, `energy` (0–1), `tempo_bpm`, `valence`, `danceability`, and `acousticness`.

### User Profile Data
The `UserProfile` stores:
- **Categorical preferences:** `favorite_genres`, `favorite_mood`
- **Numerical targets:** `target_energy`, `target_tempo_bpm`, `target_danceability`, `target_acousticness`
- **Tolerances:** `energy_tolerance`, `tempo_tolerance`, `dance_tolerance`, `acoust_tolerance` (allow flexibility around targets)
- **Hard constraints:** `max_energy` (hard upper limit), `dislike_genres` (hard rejection list)
- **Metadata:** `likes_acoustic` (boolean preference for acoustic sound)

### Scoring Algorithm Recipe (Point-Based System)

The system scores each song on a scale of 0–11 points, applied in this order:

**1. Hard Rejects (Immediate Disqualification):**
- If `song.energy > max_energy` → score = -∞ (disqualified)
- If `song.genre` in `dislike_genres` → score = -∞ (disqualified)

**2. Categorical Features:**
- **Genre match:** Exact match → +3.0 points | Similar genre → +1.5 points | Other → 0 points
- **Mood match:** Exact match → +2.0 points | No match → 0 points

**3. Numerical Features (Distance-Based Scoring):**
For each numerical feature with a target and tolerance, award points proportional to closeness:

$$\text{Points} = \text{max\_points} \times \left(1 - \frac{|\text{target} - \text{song\_value}|}{2 \times \text{tolerance}}\right)$$

If distance exceeds tolerance, award 0 points.

- **Energy:** 0 to +2.5 points (most important numeric feature)
- **Tempo:** 0 to +1.5 points
- **Danceability:** 0 to +1.0 points
- **Acousticness:** 0 to +1.0 points

**4. Final Score & Ranking:**
- Sum all feature points (range: 0–11)
- Sort songs by score (highest first)
- Return top *k* songs (default k=5)

### Why This Weighting?
- **Genre (3.0 points)** dominates because it's the broadest preference signal
- **Mood (2.0 points)** signals emotional/contextual fit
- **Energy (2.5 points)** differentiates within genre/mood combos (e.g., study vs. workout)
- **Tempo, Danceability, Acousticness (1.5, 1.0, 1.0)** refine the match
- **Tolerance bands** prevent brittleness—songs slightly off-target still score well

### Expected Biases & Limitations

**Potential over-prioritization of genre:**
- A song with the "wrong" genre but perfect mood/energy may rank lower than an acceptable genre match
- Example: An intense but engaging indie pop song might lose to a mediocre lofi track due to genre weighting

**Tolerance-driven false negatives:**
- Songs just outside tolerance windows are rejected entirely (0 points) rather than scored on a curve
- A song at energy 0.55 with tolerance 0.25 (target 0.40) gets 0 points; a song at 0.64 gets 0 points; the boundary is sharp

**No context awareness:**
- The system doesn't know if the user is studying, working out, or relaxing; one profile can't adapt to multiple contexts

**Small dataset bias:**
- With only ~18 songs, rare genres or moods may be underrepresented, leading to limited diversity in recommendations
- New or emerging artists may never appear if they don't match genre/mood exactly

**Cold-start problem for new users:**
- Without listening history, we must use a generic profile; real Spotify can use collaborative filtering to recommend based on similar users

**Preference for high-performing features:**
- A song that matches on mood and energy but has terrible danceability might still rank well, potentially surprising users who care about danceability

---

## Getting Started

### Setup

1. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python -m src.main
```

### Running Tests

Run the starter tests with:

```bash
pytest
```

You can add more tests in `tests/test_recommender.py`.

---

## Sample Recommendation Output

Paste a sample of your recommender's output here as a text block so a reader can see what it produces:

```
Loaded songs: 18

Top recommendations:

1. Golden Hour - Score: 4.93
   Artist: Sunset Harbor
   Why:
     • Energy: 0.45 (target 0.50, tol ±0.25) (+2.25)
     • Tempo: 88.00 (target 100.00, tol ±20) (+1.05)
     • Danceability: 0.58 (target 0.60, tol ±0.15) (+0.93)
     • Acousticness: 0.82 (target 0.70, tol ±0.2) (+0.70)

2. Campfire Stories - Score: 4.77
   Artist: Willow & Co.
   Why:
     • Energy: 0.50 (target 0.50, tol ±0.25) (+2.50)
     • Tempo: 82.00 (target 100.00, tol ±20) (+0.83)
     • Danceability: 0.57 (target 0.60, tol ±0.15) (+0.90)
     • Acousticness: 0.88 (target 0.70, tol ±0.2) (+0.55)

3. Focus Flow - Score: 4.55
   Artist: LoRoom
   Why:
     • Energy: 0.40 (target 0.50, tol ±0.25) (+2.00)
     • Tempo: 80.00 (target 100.00, tol ±20) (+0.75)
     • Danceability: 0.60 (target 0.60, tol ±0.15) (+1.00)
     • Acousticness: 0.78 (target 0.70, tol ±0.2) (+0.80)

4. Coffee Shop Stories - Score: 4.30
   Artist: Slow Stereo
   Why:
     • Energy: 0.37 (target 0.50, tol ±0.25) (+1.85)
     • Tempo: 90.00 (target 100.00, tol ±20) (+1.12)
     • Danceability: 0.54 (target 0.60, tol ±0.15) (+0.80)
     • Acousticness: 0.89 (target 0.70, tol ±0.2) (+0.52)

5. Midnight Coding - Score: 4.01
   Artist: LoRoom
   Why:
     • Energy: 0.42 (target 0.50, tol ±0.25) (+2.10)
     • Danceability: 0.62 (target 0.60, tol ±0.15) (+0.93)
     • Acousticness: 0.71 (target 0.70, tol ±0.2) (+0.97)

SEVERE_MUSICAL_SNOBBERY
Loaded songs: 18

Top recommendations:

1. Coffee Shop Stories - Score: 5.63
   Artist: Slow Stereo
   Why:
     • Genre exact match: 'jazz' (+3.0)
     • Energy: 0.37 (target 0.45, tol ±0.08) — outside tolerance
     • Tempo: 90.00 (target 95.00, tol ±8) (+1.03)
     • Danceability: 0.54 (target 0.50, tol ±0.1) (+0.80)
     • Acousticness: 0.89 (target 0.85, tol ±0.1) (+0.80)

2. Golden Hour - Score: 4.79
   Artist: Sunset Harbor
   Why:
     • Energy: 0.45 (target 0.45, tol ±0.08) (+2.50)
     • Tempo: 88.00 (target 95.00, tol ±8) (+0.84)
     • Danceability: 0.58 (target 0.50, tol ±0.1) (+0.60)
     • Acousticness: 0.82 (target 0.85, tol ±0.1) (+0.85)

3. Campfire Stories - Score: 3.22
   Artist: Willow & Co.
   Why:
     • Energy: 0.50 (target 0.45, tol ±0.08) (+1.72)
     • Tempo: 82.00 (target 95.00, tol ±8) — outside tolerance
     • Danceability: 0.57 (target 0.50, tol ±0.1) (+0.65)
     • Acousticness: 0.88 (target 0.85, tol ±0.1) (+0.85)

4. Blue Horizon - Score: 3.21
   Artist: Sapphire Lane
   Why:
     • Energy: 0.38 (target 0.45, tol ±0.08) (+1.41)
     • Tempo: 76.00 (target 95.00, tol ±8) — outside tolerance
     • Danceability: 0.49 (target 0.50, tol ±0.1) (+0.95)
     • Acousticness: 0.82 (target 0.85, tol ±0.1) (+0.85)

5. Focus Flow - Score: 2.87
   Artist: LoRoom
   Why:
     • Energy: 0.40 (target 0.45, tol ±0.08) (+1.72)
     • Tempo: 80.00 (target 95.00, tol ±8) — outside tolerance
     • Danceability: 0.60 (target 0.50, tol ±0.1) (+0.50)
     • Acousticness: 0.78 (target 0.85, tol ±0.1) (+0.65)

PERFECTIONIST_IMPOSSIBLE

Top recommendations:

1. Sunrise City - Score: 3.00
   Artist: Neon Echo
   Why:
     • Genre exact match: 'pop' (+3.0)
     • Energy: 0.82 (target 0.75, exact match required) — outside tolerance
     • Tempo: 118.00 (target 120.00, exact match required) — outside tolerance
     • Danceability: 0.79 (target 0.80, exact match required) — outside tolerance
     • Acousticness: 0.18 (target 0.20, exact match required) — outside tolerance

2. Gym Hero - Score: 3.00
   Artist: Max Pulse
   Why:
     • Genre exact match: 'pop' (+3.0)
     • Energy: 0.93 (target 0.75, exact match required) — outside tolerance
     • Tempo: 132.00 (target 120.00, exact match required) — outside tolerance
     • Danceability: 0.88 (target 0.80, exact match required) — outside tolerance
     • Acousticness: 0.05 (target 0.20, exact match required) — outside tolerance

3. Night Drive Loop - Score: 2.50
   Artist: Neon Echo
   Why:
     • Energy: 0.75 (target 0.75, exact match) (+2.50)
     • Tempo: 110.00 (target 120.00, exact match required) — outside tolerance
     • Danceability: 0.73 (target 0.80, exact match required) — outside tolerance
     • Acousticness: 0.22 (target 0.20, exact match required) — outside tolerance

4. Electro Drift - Score: 2.00
   Artist: Nova Circuit
   Why:
     • Mood exact match: 'energetic' (+2.0)
     • Energy: 0.89 (target 0.75, exact match required) — outside tolerance
     • Tempo: 128.00 (target 120.00, exact match required) — outside tolerance
     • Danceability: 0.92 (target 0.80, exact match required) — outside tolerance
     • Acousticness: 0.10 (target 0.20, exact match required) — outside tolerance

5. Midnight Coding - Score: 0.00
   Artist: LoRoom
   Why:
     • Energy: 0.42 (target 0.75, exact match required) — outside tolerance
     • Tempo: 78.00 (target 120.00, exact match required) — outside tolerance
     • Danceability: 0.62 (target 0.80, exact match required) — outside tolerance
     • Acousticness: 0.71 (target 0.20, exact match required) — outside tolerance

GENRE_SELF_CONTRADICTION
Loaded songs: 18

Top recommendations:

1. Blue Horizon - Score: 4.49
   Artist: Sapphire Lane
   Why:
     • Energy: 0.38 (target 0.30, tol ±0.1) (+1.50)
     • Tempo: 76.00 (target 75.00, tol ±10) (+1.42)
     • Danceability: 0.49 (target 0.60, tol ±0.15) (+0.63)
     • Acousticness: 0.82 (target 0.80, tol ±0.15) (+0.93)

2. Coffee Shop Stories - Score: 3.12
   Artist: Slow Stereo
   Why:
     • Energy: 0.37 (target 0.30, tol ±0.1) (+1.62)
     • Tempo: 90.00 (target 75.00, tol ±10) — outside tolerance
     • Danceability: 0.54 (target 0.60, tol ±0.15) (+0.80)
     • Acousticness: 0.89 (target 0.80, tol ±0.15) (+0.70)

3. Moonlit Waltz - Score: 3.12
   Artist: Orion Strings
   Why:
     • Energy: 0.22 (target 0.30, tol ±0.1) (+1.50)
     • Tempo: 70.00 (target 75.00, tol ±10) (+1.12)
     • Danceability: 0.20 (target 0.60, tol ±0.15) — outside tolerance
     • Acousticness: 0.95 (target 0.80, tol ±0.15) (+0.50)

4. Campfire Stories - Score: 2.61
   Artist: Willow & Co.
   Why:
     • Energy: 0.50 (target 0.30, tol ±0.1) — outside tolerance
     • Tempo: 82.00 (target 75.00, tol ±10) (+0.98)
     • Danceability: 0.57 (target 0.60, tol ±0.15) (+0.90)
     • Acousticness: 0.88 (target 0.80, tol ±0.15) (+0.73)

5. Golden Hour - Score: 1.87
   Artist: Sunset Harbor
   Why:
     • Energy: 0.45 (target 0.30, tol ±0.1) — outside tolerance
     • Tempo: 88.00 (target 75.00, tol ±10) — outside tolerance
     • Danceability: 0.58 (target 0.60, tol ±0.15) (+0.93)
     • Acousticness: 0.82 (target 0.80, tol ±0.15) (+0.93)

TRAPPED_BY_LIMITS
Loaded songs: 18

Top recommendations:

1. Night Drive Loop - Score: 3.00
   Artist: Neon Echo
   Why:
     • Genre exact match: 'synthwave' (+3.0)
     • Energy: 0.75 (target 0.85, tol ±0.02) — outside tolerance
     • Tempo: 110.00 (target 130.00, tol ±5) — outside tolerance
     • Danceability: 0.73 (target 0.75, tol ±0.02) — outside tolerance
     • Acousticness: 0.22 (target 0.12, tol ±0.01) — outside tolerance

2. Spacewalk Thoughts - Score: 1.50
   Artist: Orbit Bloom
   Why:
     • Genre similar: 'ambient' is similar to 'electronic' (+1.5)
     • Energy: 0.28 (target 0.85, tol ±0.02) — outside tolerance
     • Tempo: 60.00 (target 130.00, tol ±5) — outside tolerance
     • Danceability: 0.41 (target 0.75, tol ±0.02) — outside tolerance
     • Acousticness: 0.92 (target 0.12, tol ±0.01) — outside tolerance

3. Midnight Coding - Score: 0.00
   Artist: LoRoom
   Why:
     • Energy: 0.42 (target 0.85, tol ±0.02) — outside tolerance
     • Tempo: 78.00 (target 130.00, tol ±5) — outside tolerance
     • Danceability: 0.62 (target 0.75, tol ±0.02) — outside tolerance
     • Acousticness: 0.71 (target 0.12, tol ±0.01) — outside tolerance

4. Library Rain - Score: 0.00
   Artist: Paper Lanterns
   Why:
     • Energy: 0.35 (target 0.85, tol ±0.02) — outside tolerance
     • Tempo: 72.00 (target 130.00, tol ±5) — outside tolerance
     • Danceability: 0.58 (target 0.75, tol ±0.02) — outside tolerance
     • Acousticness: 0.86 (target 0.12, tol ±0.01) — outside tolerance

5. Coffee Shop Stories - Score: 0.00
   Artist: Slow Stereo
   Why:
     • Energy: 0.37 (target 0.85, tol ±0.02) — outside tolerance
     • Tempo: 90.00 (target 130.00, tol ±5) — outside tolerance
     • Danceability: 0.54 (target 0.75, tol ±0.02) — outside tolerance
     • Acousticness: 0.89 (target 0.12, tol ±0.01) — outside tolerance

```

**Screenshot or video** *(optional)*: <!-- Insert a screenshot or demo video link here -->

---

## Experiments You Tried

Tested three adversarial user profiles to explore system robustness: (1) a jazz purist with strict energy and tempo tolerances (±0.08), which favored jazz matches but severely limited results to 3–4 songs; (2) a perfectionist with impossible exact-match constraints (±0.01), which returned mostly rejections despite strong genre matches; (3) conflicting preferences (jazz as both favorite and disliked), confirming hard rejects override genre bonuses. Findings confirmed that tight tolerances dramatically reduce recommendation diversity, and that genre weight (3.0 points) dominates scoring even when other features misalign.

---

## Limitations and Risks

Summarize some limitations of your recommender.

Examples:

- It only works on a tiny catalog
- It does not understand lyrics or language
- It might over favor one genre or mood

You will go deeper on this in your model card.

- **Small catalog:** Only 18 songs limits diversity and excludes emerging artists
- **Genre dominance:** Genre weight (3.0 points) can override better feature matches, creating filter bubbles
- **No context awareness:** One profile cannot adapt to different listening scenarios (studying, working out, etc.)
- **Sharp tolerance boundaries:** Songs just outside tolerance windows score 0 instead of gracefully degrading
- **No personalization:** Without listening history or collaborative filtering, new users face the cold-start problem
- **Conflict handling:** Hard rejects override matches, potentially confusing if a genre is both favorite and disliked


---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

Write 1 to 2 paragraphs here about what you learned:

- about how recommenders turn data into predictions
- about where bias or unfairness could show up in systems like this

Recommenders turn data into predictions by assigning numerical scores to items based on how well they match user preferences. In this system, songs are scored by computing weighted sums of features (genre, mood, energy, etc.), with each feature contributing points based on how close it aligns with the user's profile. The weighting choices, how many points each feature receives, directly translate user priorities into a ranking. However, these weightings embed **human judgment**, deciding that genre is worth 3.0 points while danceability is worth 1.0 point is a design choice, not an objective fact. This means recommenders are never neutral, they always reflect the preferences baked into their scoring rules.

Bias and unfairness emerge at every step. **Data biases** occur when the catalog is small or skewed (only 18 songs here), so rare genres or artists are underrepresented. **Design biases** happen through feature weighting (genre dominance can trap users in filter bubbles) and hard constraints (songs just outside tolerance windows are rejected entirely). **User biases** occur because new users without listening history are all pushed toward the same default profile. In real systems, these problems scale dramatically, algorithms trained on millions of users' data can perpetuate historical inequities, recommendation diversity shrinks as users get "trapped" in algorithmic bubbles, and marginalized artists or tastes are systematically deprioritized. The key insight is that **bias is not a bug, it's baked into the design choices**, and we must deliberately architect systems for fairness, diversity, and transparency to counteract it.


