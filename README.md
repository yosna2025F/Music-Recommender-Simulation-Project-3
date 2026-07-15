# 🎵 Music Recommender Simulation

## Project Summary

In this project you will build and explain a small music recommender system.

Your goal is to:

- Represent songs and a user "taste profile" as data
- Design a scoring rule that turns that data into recommendations
- Evaluate what your system gets right and wrong
- Reflect on how this mirrors real world AI recommenders

Replace this paragraph with your own summary of what your version does.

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


**Screenshot or video** *(optional)*: <!-- Insert a screenshot or demo video link here -->

---

## Experiments You Tried

Use this section to document the experiments you ran. For example:

- What happened when you changed the weight on genre from 2.0 to 0.5
- What happened when you added tempo or valence to the score
- How did your system behave for different types of users

---

## Limitations and Risks

Summarize some limitations of your recommender.

Examples:

- It only works on a tiny catalog
- It does not understand lyrics or language
- It might over favor one genre or mood

You will go deeper on this in your model card.

---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

Write 1 to 2 paragraphs here about what you learned:

- about how recommenders turn data into predictions
- about where bias or unfairness could show up in systems like this



