# Sample Data Generation Instructions

## Option 1: Using Hosted Backend (Recommended if no local Python)

After deploying your backend to Render:

### Method A: Use the Frontend UI
1. Visit your deployed frontend (Vercel/Netlify)
2. Generate quizzes for each test URL
3. Open Browser DevTools (F12)
4. Go to Network tab
5. Filter by "generate-quiz"
6. Right-click response → Copy → Copy response
7. Save to `.json` files

### Method B: Use curl (if available)

```bash
# Set your backend URL
BACKEND_URL="https://wiki-quiz-backend.onrender.com"

# Generate and save each quiz
curl -X POST $BACKEND_URL/api/generate-quiz \
  -H "Content-Type: application/json" \
  -d '{"url": "https://en.wikipedia.org/wiki/Alan_Turing"}' \
  > sample_data/sample_outputs/alan-turing.json

curl -X POST $BACKEND_URL/api/generate-quiz \
  -H "Content-Type: application/json" \
  -d '{"url": "https://en.wikipedia.org/wiki/World_War_II"}' \
  > sample_data/sample_outputs/world-war-ii.json

# Continue for all 8 URLs...
```

### Method C: Use Postman
1. Download Postman: https://www.postman.com/
2. Create POST request to `https://your-backend.onrender.com/api/generate-quiz`
3. Body: `{"url": "https://en.wikipedia.org/wiki/Alan_Turing"}`
4. Send
5. Save response to file

---

## Option 2: Using Python Script (if Python available elsewhere)

If you have access to Python on another machine:

### Update the script for hosted backend:

```python
# Edit generate_samples.py line 13:
BACKEND_URL = "https://wiki-quiz-backend.onrender.com"  # Your Render URL
```

### Run:
```bash
python generate_samples.py
```

This will automatically:
- Generate quizzes for all 8 test URLs
- Save JSON files to `sample_data/sample_outputs/`
- Create a summary report

---

## Option 3: Use GitHub Codespaces (Free Python Environment)

1. Go to your GitHub repository
2. Click "Code" → "Codespaces" → "New codespace"
3. Wait for environment to load
4. Terminal will open with Python available
5. Run:
```bash
# Install requests library
pip install requests

# Update script for your backend URL
# Edit generate_samples.py line 13

# Run script
python generate_samples.py
```

6. Download generated files:
   - Right-click files → Download
   - Or commit and push to GitHub

---

## What to Generate

You need JSON outputs for these URLs:

1. `https://en.wikipedia.org/wiki/Alan_Turing` → `alan-turing.json`
2. `https://en.wikipedia.org/wiki/World_War_II` → `world-war-ii.json`
3. `https://en.wikipedia.org/wiki/Artificial_intelligence` → `artificial-intelligence.json`
4. `https://en.wikipedia.org/wiki/Albert_Einstein` → `albert-einstein.json`
5. `https://en.wikipedia.org/wiki/Python_(programming_language)` → `python-programming-language.json`
6. `https://en.wikipedia.org/wiki/Machine_learning` → `machine-learning.json`
7. `https://en.wikipedia.org/wiki/The_Beatles` → `the-beatles.json`
8. `https://en.wikipedia.org/wiki/Climate_change` → `climate-change.json`

---

## Sample JSON Structure

Each file should contain:

```json
{
  "id": 1,
  "url": "https://en.wikipedia.org/wiki/Alan_Turing",
  "title": "Alan Turing",
  "summary": "Alan Mathison Turing was an English mathematician...",
  "key_entities": {
    "people": ["Alan Turing", "Christopher Morcom"],
    "organizations": ["University of Cambridge", "Government Code and Cypher School"],
    "locations": ["London", "Bletchley Park"]
  },
  "sections": ["Early life and education", "Cryptanalysis", "Turing machine"],
  "quiz": [
    {
      "id": 1,
      "question": "Where did Alan Turing study?",
      "options": [
        "University of Cambridge",
        "Oxford University",
        "Harvard University",
        "Princeton University"
      ],
      "answer": "University of Cambridge",
      "difficulty": "easy",
      "explanation": "Turing studied at King's College, Cambridge.",
      "section": "Early life and education",
      "order": 1
    }
    // ... 7 more questions
  ],
  "related_topics": [
    "Enigma machine",
    "Cryptography",
    "Computer science",
    "Artificial intelligence",
    "Turing test",
    "Computability theory"
  ],
  "created_at": "2026-01-12T10:30:00Z"
}
```

---

## After Generation

1. Verify all 8 JSON files are in `sample_data/sample_outputs/`
2. Check each file has 8 questions
3. Commit and push to GitHub:
```bash
git add sample_data/sample_outputs/*.json
git commit -m "Add sample JSON outputs"
git push
```

---

## Tips

- Wait 30-60 seconds between requests (Gemini rate limits)
- First request to Render might take 30s (cold start)
- If generation fails, check backend logs in Render dashboard
- Each quiz should have exactly 8 questions
