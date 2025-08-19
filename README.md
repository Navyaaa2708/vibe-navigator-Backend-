# Vibe Navigator 🎶✨

An AI project that finds authentic local vibes from Reddit posts and turns them into fun "Vibe Cards" using Gemini AI.

## Features
- Google search + Reddit scraping
- Extracts comments & reviews
- Semantic search with Sentence Transformers + FAISS
- Gemini AI generates Vibe Cards

## Setup
1. Clone this repo
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create `.env` file:
   ```
   REDDIT_CLIENT_ID=your_id
   REDDIT_CLIENT_SECRET=your_secret
   GEMINI_API_KEY=your_key
   ```
4. Run:
   ```bash
   python src/main.py
   ```

## Example
```
User: "Best coffee shops in Hyderabad"
AI: ☕🌿 Cozy café with great ambiance [Review 1]
```
