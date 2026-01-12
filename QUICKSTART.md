# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Get Gemini API Key (FREE)
1. Visit: https://makersuite.google.com/app/apikey
2. Sign in with Google account
3. Click "Create API Key"
4. Copy the API key

### Step 2: Run Setup Script

**Windows:**
```bash
setup.bat
```

**Linux/Mac:**
```bash
chmod +x setup.sh
./setup.sh
```

### Step 3: Configure Environment

Edit `backend/.env`:
```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/wiki_quiz_db
GEMINI_API_KEY=your_api_key_here
```

### Step 4: Create Database

```bash
psql -U postgres
CREATE DATABASE wiki_quiz_db;
\q
```

### Step 5: Start Application

**Terminal 1 - Backend:**
```bash
cd backend
venv\Scripts\activate  # Windows
# or: source venv/bin/activate  # Linux/Mac
python -m uvicorn app.main:app --reload
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

### Step 6: Open Browser

Visit: http://localhost:3000

## 🎯 Test It Out

Try generating a quiz with:
```
https://en.wikipedia.org/wiki/Alan_Turing
```

## ⚡ Features to Try

1. **Generate Quiz**: Paste Wikipedia URL, click Generate
2. **Take Quiz**: Click "Take Quiz" button, select answers, submit
3. **View Score**: See your results with explanations
4. **Browse History**: Switch to History tab, view past quizzes
5. **Related Topics**: Click related topic links for more learning

## 🐛 Common Issues

### Backend won't start
- Check PostgreSQL is running
- Verify DATABASE_URL in .env
- Ensure Gemini API key is valid

### Frontend can't connect
- Check backend is running on port 8000
- Verify VITE_API_URL in frontend/.env

### Quiz generation takes too long
- First request may take 30-60 seconds (LLM processing)
- Subsequent requests are cached (instant)

## 📞 Need Help?

Check the main README.md for detailed documentation.
