# 🚀 Quick Deployment Guide

## For Users Without Local Python Access

If you cannot install Python locally, follow this cloud-first approach:

### Step 1: Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit: Wiki Quiz Generator"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/wiki-quiz-generator.git
git push -u origin main
```

### Step 2: Deploy Backend to Render

1. **Create PostgreSQL Database**
   - Go to https://dashboard.render.com/
   - Click "New +" → "PostgreSQL"
   - Name: `wiki-quiz-db`
   - Plan: Free
   - Click "Create Database"
   - **Copy the Internal Database URL** (starts with `postgresql://`)

2. **Deploy Backend Service**
   - Click "New +" → "Web Service"
   - Connect your GitHub repo
   - Settings:
     - **Name**: `wiki-quiz-backend`
     - **Root Directory**: `backend`
     - **Runtime**: Python 3
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
   - Add Environment Variables:
     ```
     DATABASE_URL=<paste_internal_database_url>
     GEMINI_API_KEY=<your_gemini_key>
     ENVIRONMENT=production
     ALLOWED_ORIGINS=https://your-frontend.vercel.app
     ```
   - Click "Create Web Service"
   - Wait 5-10 minutes
   - **Copy your backend URL**: `https://wiki-quiz-backend.onrender.com`

### Step 3: Deploy Frontend to Vercel

```bash
# Install Vercel CLI
npm install -g vercel

# Login
vercel login

# Deploy from frontend directory
cd frontend
vercel

# Follow prompts:
# - Setup and deploy? Yes
# - Which scope? Your account
# - Link to existing project? No
# - Project name? wiki-quiz-generator
# - Directory? ./
# - Override settings? No

# Production deployment
vercel --prod
```

**Update frontend API URL:**
Before deploying, update `frontend/src/services/api.js`:
```javascript
const API_BASE_URL = 'https://wiki-quiz-backend.onrender.com';
```

### Step 4: Generate Sample JSONs (Using Hosted Backend)

After deployment, you can generate samples using the hosted backend:

```bash
# Update generate_samples.py
# Change: BACKEND_URL = "http://localhost:8000"
# To: BACKEND_URL = "https://wiki-quiz-backend.onrender.com"

# If you have Python elsewhere (work computer, friend's PC):
python generate_samples.py
```

**OR use curl/browser:**

```bash
# Using curl (if available)
curl -X POST https://wiki-quiz-backend.onrender.com/api/generate-quiz \
  -H "Content-Type: application/json" \
  -d '{"url": "https://en.wikipedia.org/wiki/Alan_Turing"}' \
  > alan_turing.json
```

**OR use the deployed frontend:**
1. Visit your Vercel URL
2. Generate quizzes for all test URLs
3. Use browser DevTools (F12) → Network tab → Copy responses

### Step 5: Screen Recording

Use your deployed application:
1. Visit `https://your-app.vercel.app`
2. Record: Generate quiz → Take quiz → View history → Open details
3. Upload to Loom/YouTube/Google Drive

---

## Alternative: Use GitHub Codespaces (Free)

If you need to run Python:

1. Go to your GitHub repo
2. Click "Code" → "Codespaces" → "Create codespace"
3. Wait for environment to load (includes Python)
4. Run in terminal:
   ```bash
   cd backend
   pip install -r requirements.txt
   python -m uvicorn app.main:app --reload
   ```

---

## Get Gemini API Key (Required)

1. Visit: https://makersuite.google.com/app/apikey
2. Sign in with Google
3. Click "Create API Key"
4. Copy the key

**Free Tier Limits:**
- 60 requests per minute
- Perfect for this project!

---

## Troubleshooting

**Backend won't start on Render:**
- Check logs in Render dashboard
- Verify DATABASE_URL and GEMINI_API_KEY are set
- Ensure build completed successfully

**Frontend can't reach backend:**
- Verify ALLOWED_ORIGINS includes your Vercel URL
- Check CORS settings
- Confirm backend is running (visit `/health` endpoint)

**Sample generation fails:**
- Check backend is deployed and running
- Verify Gemini API key is valid
- Try with fewer URLs first

---

## Next Steps After Deployment

1. ✅ Test live application
2. ✅ Generate sample JSONs via hosted backend
3. ✅ Screen record the live app
4. ✅ Update README with hosted URLs
5. ✅ Submit!
