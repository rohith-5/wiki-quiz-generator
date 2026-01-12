# Troubleshooting Guide

## 🔧 Common Issues and Solutions

---

## Backend Issues

### 1. Backend Won't Start

#### Error: `ModuleNotFoundError: No module named 'fastapi'`
**Cause**: Dependencies not installed

**Solution**:
```bash
cd backend
# Activate virtual environment first!
venv\Scripts\activate  # Windows
# or: source venv/bin/activate  # Linux/Mac

pip install -r requirements.txt
```

#### Error: `sqlalchemy.exc.OperationalError: could not connect to server`
**Cause**: PostgreSQL not running or wrong connection string

**Solutions**:
1. Check PostgreSQL is running:
   ```bash
   # Windows
   services.msc  # Look for PostgreSQL service
   
   # Linux/Mac
   sudo service postgresql status
   ```

2. Verify DATABASE_URL in `backend/.env`:
   ```env
   DATABASE_URL=postgresql://username:password@localhost:5432/wiki_quiz_db
   ```

3. Create database if missing:
   ```bash
   psql -U postgres
   CREATE DATABASE wiki_quiz_db;
   \q
   ```

#### Error: `google.api_core.exceptions.InvalidArgument: API key not valid`
**Cause**: Invalid or missing Gemini API key

**Solution**:
1. Get new API key: https://makersuite.google.com/app/apikey
2. Update `backend/.env`:
   ```env
   GEMINI_API_KEY=your_actual_key_here
   ```
3. Restart backend

---

### 2. Quiz Generation Fails

#### Error: `Failed to fetch Wikipedia article`
**Cause**: Invalid URL or network issue

**Solutions**:
1. Verify URL format:
   - ✅ Correct: `https://en.wikipedia.org/wiki/Alan_Turing`
   - ❌ Wrong: `https://wikipedia.com` or `https://en.wikipedia.org`

2. Check internet connection

3. Try different article

#### Error: `Quiz generation timeout`
**Cause**: LLM taking too long or API issues

**Solutions**:
1. Wait 60 seconds (first request is slow)
2. Check Gemini API quota: https://makersuite.google.com
3. Try again (may be temporary API issue)

#### Error: `Failed to parse LLM response`
**Cause**: LLM returned invalid format

**Solution**:
- This triggers automatic fallback
- Retry with different article
- Check Gemini API status

---

### 3. Database Issues

#### Error: `relation "quizzes" does not exist`
**Cause**: Database tables not created

**Solution**:
```python
# Tables are created automatically on first run
# If not, try:
cd backend
python -c "from app.database import engine, Base; from app.models import Quiz, Question; Base.metadata.create_all(bind=engine)"
```

#### Error: `duplicate key value violates unique constraint`
**Cause**: Trying to add same URL twice

**Solution**:
- This is expected behavior (caching feature)
- The existing quiz will be returned
- No action needed

---

## Frontend Issues

### 1. Frontend Won't Start

#### Error: `npm: command not found`
**Cause**: Node.js not installed

**Solution**:
1. Install Node.js: https://nodejs.org (v18+)
2. Verify: `node --version`
3. Try again

#### Error: `Error: Cannot find module`
**Cause**: Dependencies not installed

**Solution**:
```bash
cd frontend
npm install
```

#### Error: `Port 3000 is already in use`
**Cause**: Another app using port 3000

**Solution**:
```bash
# Option 1: Kill process on port 3000
# Windows:
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# Linux/Mac:
lsof -ti:3000 | xargs kill -9

# Option 2: Use different port
npm run dev -- --port 3001
```

---

### 2. API Connection Issues

#### Error: `Network Error` or `ERR_CONNECTION_REFUSED`
**Cause**: Backend not running

**Solution**:
1. Check backend is running: http://localhost:8000/health
2. Start backend if needed
3. Verify `VITE_API_URL` in `frontend/.env`

#### Error: `CORS policy: No 'Access-Control-Allow-Origin' header`
**Cause**: CORS not configured

**Solution**:
1. Check `backend/.env`:
   ```env
   ALLOWED_ORIGINS=http://localhost:3000,http://localhost:5173
   ```
2. Restart backend after changing .env

---

### 3. UI Issues

#### Issue: Page is blank
**Solutions**:
1. Check browser console for errors (F12)
2. Clear browser cache (Ctrl+Shift+Delete)
3. Try incognito/private mode
4. Check network tab for failed requests

#### Issue: Quiz doesn't display
**Solutions**:
1. Check browser console for errors
2. Verify API response in Network tab
3. Check backend logs for errors

---

## Development Issues

### 1. Environment Variables Not Loading

#### Backend (.env not working)
**Solution**:
```bash
# Ensure .env is in backend/ directory
# Restart backend after changing .env
# Check file encoding (UTF-8, no BOM)
```

#### Frontend (.env not working)
**Solution**:
```bash
# Ensure variables start with VITE_
# Example: VITE_API_URL (not API_URL)
# Restart dev server after changing .env
```

---

### 2. Import Errors

#### Error: `ModuleNotFoundError: No module named 'app'`
**Cause**: Running from wrong directory

**Solution**:
```bash
# Backend must be run from backend/ directory
cd backend
python -m uvicorn app.main:app --reload
```

---

### 3. Virtual Environment Issues

#### Issue: Can't activate venv on Windows
**Solution**:
```powershell
# If execution policy error:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then activate:
venv\Scripts\activate
```

#### Issue: Wrong Python version
**Solution**:
```bash
# Recreate venv with specific Python version
rm -rf venv
python3.11 -m venv venv
```

---

## Production/Deployment Issues

### 1. Render Deployment

#### Issue: Build fails
**Solutions**:
1. Check build logs in Render dashboard
2. Verify `requirements.txt` is correct
3. Ensure Python version compatible (3.9+)
4. Check start command is correct

#### Issue: Database connection fails
**Solutions**:
1. Use **Internal Database URL** (not External)
2. Format: `postgresql://user:pass@host/db`
3. Check DATABASE_URL environment variable
4. Ensure database is in same region

#### Issue: Backend returns 500 errors
**Solutions**:
1. Check Render logs
2. Verify GEMINI_API_KEY is set
3. Check DATABASE_URL is correct
4. Ensure all environment variables set

---

### 2. Vercel Deployment

#### Issue: API calls fail in production
**Solutions**:
1. Update `VITE_API_URL` to backend URL
2. Update backend `ALLOWED_ORIGINS` to frontend URL
3. Redeploy both backend and frontend
4. Clear browser cache

#### Issue: Environment variables not working
**Solutions**:
1. Add in Vercel Dashboard → Settings → Environment Variables
2. Must start with `VITE_`
3. Redeploy after adding variables

---

## LLM/API Issues

### 1. Gemini API Quota Exceeded

**Error**: `429 Too Many Requests`

**Solutions**:
1. Wait for quota reset (usually 1 minute)
2. Check quota: https://makersuite.google.com
3. Consider upgrading to paid tier

### 2. Poor Quiz Quality

**Issue**: Questions are irrelevant or incorrect

**Solutions**:
1. Try different Wikipedia article
2. Check article has substantial content (>500 words)
3. Avoid disambiguation pages
4. Verify article is in English

---

## Database Issues

### 1. PostgreSQL Won't Start

#### Windows
```cmd
# Start PostgreSQL service
net start postgresql-x64-14
```

#### Linux
```bash
sudo service postgresql start
# or
sudo systemctl start postgresql
```

#### Mac
```bash
brew services start postgresql
# or
pg_ctl -D /usr/local/var/postgres start
```

---

### 2. Can't Connect to PostgreSQL

**Solutions**:
1. Check PostgreSQL is running
2. Verify credentials:
   ```bash
   psql -U postgres  # Should connect
   ```
3. Check pg_hba.conf allows local connections
4. Verify port 5432 is not blocked

---

## Performance Issues

### 1. Quiz Generation is Slow

**Expected**: 30-60 seconds for first request

**If slower**:
1. Check internet connection
2. Try shorter Wikipedia article
3. Check Gemini API status
4. Verify backend logs for errors

### 2. Frontend is Slow

**Solutions**:
1. Check browser console for errors
2. Clear browser cache
3. Check network tab for slow requests
4. Verify backend is responding quickly

---

## Testing Issues

### 1. Sample URLs Don't Work

**Solutions**:
1. Ensure backend is running
2. Check URL format (must include https://)
3. Try copy-pasting URL manually
4. Verify internet connection

---

## Quick Diagnostic Commands

### Check Backend Health
```bash
curl http://localhost:8000/health
# Should return: {"status":"healthy"}
```

### Check Database Connection
```bash
psql -U postgres -d wiki_quiz_db -c "SELECT COUNT(*) FROM quizzes;"
```

### Check Frontend Build
```bash
cd frontend
npm run build
# Should complete without errors
```

### Check Python Packages
```bash
cd backend
pip list | grep fastapi
pip list | grep langchain
```

---

## Still Having Issues?

### 1. Check Logs

**Backend logs**:
```bash
# Terminal output shows detailed errors
# Look for stack traces and error messages
```

**Frontend logs**:
```bash
# Browser console (F12)
# Look for red errors
```

### 2. Verify Versions

```bash
# Python
python --version  # Should be 3.9+

# Node.js
node --version  # Should be 18+

# PostgreSQL
psql --version  # Should be 14+
```

### 3. Clean Install

```bash
# Backend
cd backend
rm -rf venv
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# Frontend
cd frontend
rm -rf node_modules
npm install
```

### 4. Reset Database

```bash
psql -U postgres
DROP DATABASE wiki_quiz_db;
CREATE DATABASE wiki_quiz_db;
\q
```

---

## Error Message Index

Quick lookup for common errors:

| Error Message | Section |
|---------------|---------|
| ModuleNotFoundError | Backend Issues → Backend Won't Start |
| OperationalError | Backend Issues → Backend Won't Start |
| Invalid API key | Backend Issues → Backend Won't Start |
| Network Error | Frontend Issues → API Connection Issues |
| CORS policy | Frontend Issues → API Connection Issues |
| Port already in use | Frontend Issues → Frontend Won't Start |
| 429 Too Many Requests | LLM/API Issues → Gemini API Quota |
| relation does not exist | Database Issues |

---

## Getting Help

### Resources
1. Check README.md for setup instructions
2. Review QUICKSTART.md for quick setup
3. Check PROJECT_SUMMARY.md for architecture

### Community
- GitHub Issues (if repository public)
- Stack Overflow (for general Python/React questions)
- Gemini API Forum
- FastAPI Discord

---

*Most issues can be resolved by following this guide! 🎯*
