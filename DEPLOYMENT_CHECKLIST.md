# 📋 Pre-Deployment Checklist

Complete this checklist before deploying to ensure smooth deployment.

## ✅ Required Before Deployment

### 1. Gemini API Key
- [ ] Obtained from https://makersuite.google.com/app/apikey
- [ ] Key is valid and working
- [ ] Noted for Render environment variables

### 2. GitHub Repository
- [ ] Repository created on GitHub
- [ ] Repository is public (or private with Render access)
- [ ] `.gitignore` includes `.env` files
- [ ] No sensitive data in repository

### 3. Backend Configuration
- [ ] `backend/.env.example` exists with all variables
- [ ] `backend/requirements.txt` is complete
- [ ] Database models are finalized
- [ ] CORS origins configured for production

### 4. Frontend Configuration
- [ ] `frontend/package.json` has all dependencies
- [ ] Build script is configured correctly
- [ ] API base URL is configurable
- [ ] Environment variables documented

---

## 📝 Deployment Steps

### Phase 1: Push to GitHub

```bash
# Initialize git (if not already)
cd C:\wiki-quiz-generator
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Complete Wiki Quiz Generator"

# Create GitHub repo at https://github.com/new
# Then link and push:
git remote add origin https://github.com/YOUR_USERNAME/wiki-quiz-generator.git
git branch -M main
git push -u origin main
```

**Verify:**
- [ ] All files pushed to GitHub
- [ ] `.env` files NOT in repository
- [ ] README.md displays correctly

---

### Phase 2: Deploy Backend (Render)

#### 2.1 Create PostgreSQL Database

1. Go to https://dashboard.render.com/
2. Sign up/Login (can use GitHub)
3. Click "New +" → "PostgreSQL"
4. Configure:
   - **Name**: `wiki-quiz-db`
   - **Database**: `wiki_quiz_db`
   - **User**: (auto-generated)
   - **Region**: Oregon (US West) - closest to most users
   - **PostgreSQL Version**: 16
   - **Plan**: Free
5. Click "Create Database"
6. **IMPORTANT**: Copy the **Internal Database URL**
   - Format: `postgresql://wiki_quiz_db_user:...@dpg-.../wiki_quiz_db`
   - Save this for the next step

**Verify:**
- [ ] Database status is "Available"
- [ ] Internal URL copied and saved

#### 2.2 Deploy Backend Web Service

1. Click "New +" → "Web Service"
2. Connect GitHub repository
   - Click "Connect GitHub"
   - Authorize Render
   - Select your repository
3. Configure:
   - **Name**: `wiki-quiz-backend`
   - **Region**: Same as database (Oregon)
   - **Branch**: `main`
   - **Root Directory**: `backend`
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
   - **Instance Type**: Free

4. Add Environment Variables (click "Advanced"):
   ```
   DATABASE_URL=<paste_your_internal_database_url>
   GEMINI_API_KEY=<your_gemini_api_key>
   ENVIRONMENT=production
   BACKEND_HOST=0.0.0.0
   BACKEND_PORT=8000
   ALLOWED_ORIGINS=*
   ```
   
   Note: Set `ALLOWED_ORIGINS=*` initially, update after frontend deployment

5. Click "Create Web Service"
6. Wait 5-10 minutes for deployment
7. **IMPORTANT**: Copy your backend URL
   - Format: `https://wiki-quiz-backend.onrender.com`
   - You'll need this for frontend

**Verify:**
- [ ] Build completed successfully
- [ ] Service is "Live"
- [ ] Visit `https://your-backend.onrender.com/health` - should return `{"status":"healthy"}`
- [ ] Visit `https://your-backend.onrender.com/` - should return API info

**Common Issues:**
- Build fails: Check requirements.txt is in backend/ folder
- Service crashes: Check logs, verify DATABASE_URL format
- Database connection fails: Use Internal URL, not External

---

### Phase 3: Deploy Frontend (Vercel)

#### 3.1 Update Frontend API URL

**Option A: Environment Variable (Recommended)**

Create `frontend/.env.production`:
```env
VITE_API_URL=https://wiki-quiz-backend.onrender.com
```

Update `frontend/src/services/api.js`:
```javascript
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';
```

**Option B: Direct Update**

Update `frontend/src/services/api.js`:
```javascript
const API_BASE_URL = 'https://wiki-quiz-backend.onrender.com';
```

Commit changes:
```bash
git add .
git commit -m "Update API URL for production"
git push
```

#### 3.2 Deploy to Vercel

**Method 1: Vercel Dashboard (Easiest)**

1. Go to https://vercel.com/
2. Sign up/Login with GitHub
3. Click "Add New" → "Project"
4. Import your GitHub repository
5. Configure:
   - **Framework Preset**: Vite
   - **Root Directory**: `frontend`
   - **Build Command**: `npm run build`
   - **Output Directory**: `dist`
6. Add Environment Variables:
   - `VITE_API_URL` = `https://wiki-quiz-backend.onrender.com`
7. Click "Deploy"
8. Wait 2-5 minutes
9. **IMPORTANT**: Copy your frontend URL
   - Format: `https://wiki-quiz-generator.vercel.app`

**Method 2: Vercel CLI**

```bash
# Install Vercel CLI (requires npm)
npm install -g vercel

# Login
vercel login

# Deploy
cd frontend
vercel

# Follow prompts, then:
vercel --prod
```

**Verify:**
- [ ] Deployment successful
- [ ] Visit your Vercel URL
- [ ] UI loads correctly
- [ ] Can enter Wikipedia URL

---

### Phase 4: Update Backend CORS

1. Go back to Render dashboard
2. Open your backend service
3. Click "Environment"
4. Update `ALLOWED_ORIGINS`:
   ```
   https://wiki-quiz-generator.vercel.app,https://wiki-quiz-generator-*.vercel.app
   ```
5. Save (service will redeploy automatically)
6. Wait 2-3 minutes

**Verify:**
- [ ] Backend redeployed
- [ ] Frontend can now call backend
- [ ] Generate a test quiz

---

## 🧪 Testing Deployed Application

### Backend Tests

1. Health Check
   ```
   GET https://wiki-quiz-backend.onrender.com/health
   Expected: {"status":"healthy"}
   ```

2. Root Endpoint
   ```
   GET https://wiki-quiz-backend.onrender.com/
   Expected: API info with endpoints
   ```

3. Generate Quiz (use curl or Postman)
   ```bash
   curl -X POST https://wiki-quiz-backend.onrender.com/api/generate-quiz \
     -H "Content-Type: application/json" \
     -d '{"url":"https://en.wikipedia.org/wiki/Alan_Turing"}'
   ```
   Expected: Quiz JSON with 8 questions

### Frontend Tests

- [ ] Homepage loads
- [ ] Can input Wikipedia URL
- [ ] Generate Quiz button works
- [ ] Quiz displays with all sections
- [ ] Take Quiz mode works
- [ ] History tab loads
- [ ] Details modal opens
- [ ] All styling looks correct
- [ ] Responsive on mobile

### End-to-End Test

1. Visit frontend URL
2. Enter: `https://en.wikipedia.org/wiki/Python_(programming_language)`
3. Click "Generate Quiz"
4. Wait 30-60 seconds
5. Verify quiz displays
6. Take the quiz
7. Submit and see score
8. Go to History tab
9. Click "Details" on the quiz
10. Verify modal shows same quiz

**All working?**
- [ ] Yes → Proceed to documentation
- [ ] No → Check troubleshooting below

---

## 🎬 Generate Sample Data & Screen Recording

### Generate Sample JSONs

Now that backend is deployed, generate samples:

See [GENERATE_SAMPLES_GUIDE.md](GENERATE_SAMPLES_GUIDE.md) for detailed instructions.

Quick method using deployed frontend:
1. Generate quiz for each test URL
2. Open DevTools (F12) → Network
3. Find "generate-quiz" request
4. Copy response
5. Save as JSON files

### Screen Recording

1. Use OBS Studio, Loom, or Windows Game Bar (Win+G)
2. Record 2-3 minutes showing:
   - Enter Wikipedia URL
   - Quiz generation (show loading)
   - Display of quiz with all sections
   - Take quiz mode
   - Submit and see score
   - History tab
   - Open details modal
3. Upload to YouTube/Loom/Google Drive
4. Add link to README

---

## 📄 Update Documentation

### Update README.md

Add at the top:
```markdown
## 🌐 Live Demo

- **Frontend**: https://wiki-quiz-generator.vercel.app
- **Backend API**: https://wiki-quiz-backend.onrender.com
- **API Docs**: https://wiki-quiz-backend.onrender.com/docs
- **Screen Recording**: [YouTube/Loom Link]

## 📸 Screenshots

[Add your screenshots here]
```

### Commit Final Changes

```bash
git add .
git commit -m "Add live demo URLs and screenshots"
git push
```

---

## ✅ Final Submission Checklist

- [ ] GitHub repository is public
- [ ] Backend deployed and accessible
- [ ] Frontend deployed and accessible
- [ ] Sample JSON files in repository (8 files)
- [ ] Screenshots in repository or README
- [ ] Screen recording uploaded and linked
- [ ] README.md includes:
  - [ ] Live demo links
  - [ ] Screenshots
  - [ ] Tech stack
  - [ ] Features list
  - [ ] Setup instructions
  - [ ] Deployment guide
- [ ] PROMPT_TEMPLATES.md exists
- [ ] All code properly commented
- [ ] .env files NOT in repository

---

## 🎉 You're Done!

Submit:
1. ✅ GitHub Repository URL
2. ✅ Hosted Frontend URL
3. ✅ Hosted Backend URL
4. ✅ Screen Recording Link

---

## 🔧 Troubleshooting

### Backend Issues

**Problem**: Build fails on Render
- Check `requirements.txt` is in `backend/` folder
- Verify all dependencies are listed
- Check Python version compatibility

**Problem**: Service crashes on startup
- Check logs in Render dashboard
- Verify DATABASE_URL is Internal URL
- Verify GEMINI_API_KEY is set

**Problem**: Database connection fails
- Use Internal Database URL (not External)
- Format: `postgresql://user:pass@internal-host/db`
- Check database is in same region

### Frontend Issues

**Problem**: Build fails on Vercel
- Check `package.json` in `frontend/` folder
- Verify build command: `npm run build`
- Check output directory: `dist`

**Problem**: Can't reach backend
- Check API URL in api.js
- Verify CORS settings in backend
- Check backend is running

**Problem**: 404 on routes
- Add `vercel.json` in frontend:
```json
{
  "rewrites": [{ "source": "/(.*)", "destination": "/" }]
}
```

### General Issues

**Problem**: CORS errors
- Update ALLOWED_ORIGINS in backend
- Include both main URL and preview URLs
- Use wildcard for Vercel previews: `*.vercel.app`

**Problem**: Slow first request
- Render free tier has cold starts
- First request may take 30-60 seconds
- Subsequent requests are fast

**Problem**: Rate limiting
- Gemini free tier: 60 requests/minute
- Add delays between requests
- Implement retry logic
