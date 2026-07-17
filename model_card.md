# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name

**RhythmRadar 1.0**

---

## 2. Goal / Task

This recommender tries to suggest songs that match a user's stated mood and genre taste. It uses numeric preferences like energy, tempo, danceability, and acousticness. It is designed to help explore a small song catalog with a simple content-based score.

---

## 3. Data Used

The catalog has 18 songs. Each song includes title, artist, genre, mood, energy, tempo, valence, danceability, and acousticness. The data covers pop, lofi, rock, ambient, jazz, folk, metal, classical, and a few other styles. It does not include play counts, user history, artist similarity, or lyrics.

---

## 4. Algorithm Summary

The model gives points when a song matches the user's genre or mood. It also adds points when a song is close to the target energy, tempo, danceability, and acousticness. If a song is in the disliked genre or too high energy, it can be rejected entirely. The final ranking is based on the total score.

---

## 5. Observed Behavior / Biases

The system works well for clear genre and mood tastes. It struggles when a profile is too strict or contradictory. Narrow tolerances can create a filter bubble that returns few songs. Manual genre similarity and fixed penalties can also favor common tastes and undercount rare genres.

---

## 6. Evaluation Process

I tested normal profiles like happy pop, chill lofi, and intense rock. I also tested edge profiles with very narrow tolerances, impossible energy limits, and genre contradictions. I compared which songs came back and why. For example, the happy pop profile preferred high-energy pop songs, while the chill lofi profile shifted to mellow, acoustic tracks.

---

## 7. Intended Use and Non-Intended Use

This system is meant for classroom exploration and simple playlist-style matching. It is good for learning how song features and preferences combine. It is not meant for real commercial recommendation, personal listening history, or replacing a full streaming service.

---

## 8. Ideas for Improvement

- Add a way to relax tolerances when too few songs match.
- Use more data like popularity, user history, or artist similarity.
- Add a small diversity step so the top list is not too narrow.

---

## 9. Personal Reflection

I learned that simple scoring can work but is easy to overfit. The system is good at matching explicit energy and genre asks. It is less good when users want very specific or unusual tastes. This project shows how much care is needed to avoid filter bubbles.
