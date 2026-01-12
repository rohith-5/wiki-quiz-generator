# 🚀 Getting Started - First Time Setup

Welcome! This guide will help you set up and run the Wiki Quiz Generator for the first time.

---

## ⏱️ Time Required: ~20 minutes

---

## Step 1: Prerequisites (5 minutes)

### Install Required Software

1. **Python 3.9+**
   - Download: https://www.python.org/downloads/
   - During installation: ✅ Check "Add Python to PATH"
   - Verify: `python --version`

2. **Node.js 18+**
   - Download: https://nodejs.org/ (LTS version)
   - Verify: `node --version` and `npm --version`

3. **PostgreSQL 14+**
   - Windows: https://www.postgresql.org/download/windows/
   - Mac: `brew install postgresql`
   - Linux: `sudo apt install postgresql postgresql-contrib`
   - During installation: Remember the password you set!

4. **Git** (if not already installed)
   - Download: https://git-scm.com/downloads

---

## Step 2: Get Gemini API Key (2 minutes)

This is **FREE** and required for quiz generation!

1. Go to: **https://makersuite.google.com/app/apikey**
2. Sign in with your Google account
3. Click "**Create API Key**"
4. Click "**Create API key in new project**"
5. **Copy the key** (you'll need it in Step 4)

📝 Keep this key safe - you'll paste it in the configuration file.

---

## Step 3: Download Project (1 minute)

```bash
# If you have the repository URL:
git clone <repository-url>
cd wiki-quiz-generator

# OR if you have a ZIP file:
# Extract it and navigate to the folder
cd wiki-quiz-generator
```

---

## Step 4: Automated Setup (5 minutes)

### Windows Users:

```cmd
setup.bat
```

### Mac/Linux Users:

```bash
chmod +x setup.sh
./setup.sh
```

This script will:
- ✅ Check Python and Node.js are installed
- ✅ Create Python virtual environment
- ✅ Install all backend dependencies
- ✅ Install all frontend dependencies
- ✅ Create .env configuration files

---

## Step 5: Configure Environment (3 minutes)

### 5.1 Create PostgreSQL Database

```bash
# Open PostgreSQL command line
psql -U postgres

# Enter the password you set during PostgreSQL installation

# Create the database
CREATE DATABASE wiki_quiz_db;

# Verify it was created
\l

# Exit
\q
```

### 5.2 Configure Backend

Open `backend/.env` in any text editor and update these values:

```env
# Update with your PostgreSQL credentials
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/wiki_quiz_db

# Paste your Gemini API key here
GEMINI_API_KEY=paste_your_key_here

# These can stay as-is for local development
BACKEND_HOST=0.0.0.0
BACKEND_PORT=8000
ENVIRONMENT=development
ALLOWED_ORIGINS=http://localhost:3000,http://localhost:5173
```

**Replace**:
- `YOUR_PASSWORD` with your PostgreSQL password
- `paste_your_key_here` with your Gemini API key from Step 2

---

## Step 6: Start the Application (2 minutes)

You need **TWO terminal windows** (or tabs).

### Terminal 1 - Backend

```bash
cd backend

# Activate virtual environment
# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate

# Start backend
python -m uvicorn app.main:app --reload
```

✅ **Success**: You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

🌐 Test: Open http://localhost:8000/health in browser
- Should show: `{"status":"healthy"}`

---

### Terminal 2 - Frontend

```bash
cd frontend

# Start frontend
npm run dev
```

✅ **Success**: You should see:
```
  VITE v5.0.11  ready in XXX ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
```

---

## Step 7: Use the Application! (2 minutes)

1. **Open your browser**: http://localhost:3000

2. **Generate your first quiz**:
   - Paste this URL: `https://en.wikipedia.org/wiki/Alan_Turing`
   - Click "🚀 Generate Quiz"
   - Wait 30-60 seconds (first quiz takes time!)
   - See your generated quiz! 🎉

3. **Try the features**:
   - 📝 Take the quiz (select answers and submit)
   - 📚 Go to History tab (see your generated quiz)
   - 🔍 Click Details to view again

---

## ✅ Success Checklist

- [ ] Backend running on port 8000
- [ ] Frontend running on port 3000
- [ ] Can access http://localhost:3000 in browser
- [ ] Generated at least one quiz successfully
- [ ] Quiz appears in History tab

---

## 🎯 What to Try Next

### Test Different Articles

```
https://en.wikipedia.org/wiki/World_War_II
https://en.wikipedia.org/wiki/Artificial_intelligence
https://en.wikipedia.org/wiki/Albert_Einstein
https://en.wikipedia.org/wiki/Python_(programming_language)
```

### Explore Features

1. **Take Quiz Mode**
   - Click "Take Quiz" button
   - Select answers for all questions
   - Click "Submit Quiz"
   - See your score!

2. **History View**
   - Switch to "History" tab
   - See all your generated quizzes
   - Click "Details" to view any quiz again

3. **Related Topics**
   - Scroll down in any quiz
   - Click related topic links
   - Generate quizzes for those topics too!

---

## 🐛 Something Not Working?

### Quick Fixes

1. **Backend error "Module not found"**
   ```bash
   cd backend
   venv\Scripts\activate  # or: source venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Frontend error "Cannot find module"**
   ```bash
   cd frontend
   npm install
   ```

3. **Database connection error**
   - Check PostgreSQL is running
   - Verify password in `backend/.env`
   - Make sure database `wiki_quiz_db` exists

4. **Port already in use**
   ```bash
   # Windows - kill process on port 8000:
   netstat -ano | findstr :8000
   taskkill /PID <PID> /F
   
   # Mac/Linux:
   lsof -ti:8000 | xargs kill -9
   ```

### Still Having Issues?

Check `TROUBLESHOOTING.md` for detailed solutions!

---

## 📚 Learn More

- **README.md**: Complete documentation
- **PROJECT_SUMMARY.md**: Technical architecture
- **DEPLOYMENT.md**: Deploy to production
- **TESTING_CHECKLIST.md**: Test everything

---

## 🎊 Congratulations!

You've successfully set up the Wiki Quiz Generator! 

Now you can:
- ✅ Generate AI-powered quizzes from Wikipedia
- ✅ Take interactive quizzes with scoring
- ✅ Browse your quiz history
- ✅ Learn about different topics

**Enjoy generating quizzes!** 🚀

---

## 💡 Pro Tips

1. **First quiz is slow** (30-60s) - this is normal! Gemini needs time to generate quality questions.

2. **Cached quizzes are instant** - if you generate a quiz for the same URL again, it returns immediately from cache!

3. **Best articles for quizzes**:
   - Biographies (people)
   - Historical events
   - Scientific concepts
   - Technology topics
   - Avoid disambiguation pages

4. **Keep terminals open** - Both backend and frontend need to stay running!

5. **Browser console is your friend** - Press F12 to see detailed errors if something goes wrong.

---

*Ready to deploy? Check out DEPLOYMENT.md!* 🌐
