# Deployment Guide

## 🚀 Deploying to Production

### Prerequisites
- GitHub account
- Render account (backend + database)
- Vercel/Netlify account (frontend)
- Gemini API key

---

## Backend Deployment (Render)

### Step 1: Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin <your-repo-url>
git push -u origin main
```

### Step 2: Create PostgreSQL Database

1. Go to [Render Dashboard](https://dashboard.render.com/)
2. Click "New +" → "PostgreSQL"
3. Configure:
   - **Name**: `wiki-quiz-db`
   - **Database**: `wiki_quiz_db`
   - **User**: (auto-generated)
   - **Region**: Choose closest to you
   - **Plan**: Free
4. Click "Create Database"
5. **Copy the Internal Database URL** (starts with `postgresql://`)

### Step 3: Deploy Backend Service

1. Click "New +" → "Web Service"
2. Connect your GitHub repository
3. Configure:
   - **Name**: `wiki-quiz-backend`
   - **Region**: Same as database
   - **Branch**: `main`
   - **Root Directory**: `backend`
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
   - **Plan**: Free

4. Add Environment Variables:
   ```
   DATABASE_URL=<paste-internal-database-url>
   GEMINI_API_KEY=<your-gemini-api-key>
   ENVIRONMENT=production
   ALLOWED_ORIGINS=https://your-frontend-url.vercel.app
   ```

5. Click "Create Web Service"

6. Wait for deployment (5-10 minutes)

7. **Copy your backend URL**: `https://wiki-quiz-backend.onrender.com`

---

## Frontend Deployment (Vercel)

### Step 1: Install Vercel CLI

```bash
npm install -g vercel
```

### Step 2: Configure Environment

Edit `frontend/.env`:
```env
VITE_API_URL=https://wiki-quiz-backend.onrender.com
```

### Step 3: Deploy

```bash
cd frontend
vercel login
vercel --prod
```

Follow the prompts:
- Setup and deploy: Yes
- Which scope: Your account
- Link to existing project: No
- Project name: wiki-quiz-frontend
- Directory: ./
- Override settings: No

### Step 4: Update Backend CORS

Go back to Render → Backend Service → Environment:

Update `ALLOWED_ORIGINS`:
```
ALLOWED_ORIGINS=https://your-frontend-url.vercel.app
```

---

## Alternative: Frontend on Netlify

### Deploy with Netlify

```bash
cd frontend
npm install -g netlify-cli
netlify login
netlify deploy --prod
```

Configuration:
- Build command: `npm run build`
- Publish directory: `dist`

Add Environment Variable in Netlify Dashboard:
```
VITE_API_URL=https://wiki-quiz-backend.onrender.com
```

---

## Post-Deployment Checklist

- [ ] Backend health check works: `https://your-backend.onrender.com/health`
- [ ] Frontend loads correctly
- [ ] Can generate quiz from Wikipedia URL
- [ ] Quiz appears in history tab
- [ ] Take quiz mode works
- [ ] All API calls succeed (check browser console)

---

## Monitoring

### Backend Logs (Render)
1. Go to Render Dashboard
2. Click on your backend service
3. Go to "Logs" tab
4. Monitor real-time logs

### Frontend Logs (Vercel)
1. Go to Vercel Dashboard
2. Click on your project
3. Go to "Deployments"
4. Click on latest deployment → "View Function Logs"

---

## Custom Domain (Optional)

### Vercel Custom Domain
1. Vercel Dashboard → Project → Settings → Domains
2. Add your domain
3. Update DNS records as instructed

### Render Custom Domain
1. Render Dashboard → Service → Settings → Custom Domains
2. Add your domain
3. Update DNS records as instructed

---

## Scaling Considerations

### Free Tier Limits
- **Render**: Spins down after 15 min inactivity, cold start takes 30-60s
- **Vercel**: 100GB bandwidth/month
- **PostgreSQL**: 1GB storage, 97 hours/month (sleeps after inactivity)

### Upgrading
For production use:
- Upgrade Render to Starter plan ($7/month) for always-on
- Upgrade PostgreSQL to Standard plan ($7/month)
- Consider Gemini API paid tier for higher rate limits

---

## Troubleshooting

### Backend not responding
- Check Render logs for errors
- Verify DATABASE_URL is correct
- Ensure database is running

### CORS errors
- Update ALLOWED_ORIGINS in backend
- Redeploy backend after changing env vars

### Database connection issues
- Use Internal Database URL (not External)
- Check database is not sleeping
- Verify connection string format

---

## Environment Variables Summary

### Backend (Render)
```
DATABASE_URL=postgresql://user:pass@host/db
GEMINI_API_KEY=your_key
ENVIRONMENT=production
ALLOWED_ORIGINS=https://your-frontend-url.vercel.app
```

### Frontend (Vercel/Netlify)
```
VITE_API_URL=https://your-backend.onrender.com
```

---

## Cost Summary

### Free Tier (Recommended for Assignment)
- Render Web Service: Free
- Render PostgreSQL: Free (with limitations)
- Vercel: Free
- Gemini API: Free (60 requests/minute)

**Total: $0/month**

### Production Tier
- Render Starter: $7/month
- PostgreSQL Standard: $7/month
- Vercel Pro: $20/month
- Gemini API Pro: Pay per use

**Total: ~$34/month + API usage**

---

## Support

For deployment issues:
- Render Docs: https://render.com/docs
- Vercel Docs: https://vercel.com/docs
- Netlify Docs: https://docs.netlify.com
