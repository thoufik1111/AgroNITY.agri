# ✅ Deployment Checklist

## 🔧 Prerequisites
- [ ] Git installed
- [ ] Git LFS installed (https://git-lfs.github.com/)
- [ ] GitHub account created
- [ ] Render.com account created

---

## 📦 BACKEND DEPLOYMENT

### 1. Setup Git LFS
```bash
cd "c:\Users\Mohammed thoufik\OneDrive\Desktop\Micro projects\SIH2025\AgroNITY\AgroNity-Model-main"
git lfs install
```

### 2. Initialize Repository
```bash
git init
git lfs track "*.pkl"
git lfs track "*.h5"
git lfs track "*.joblib"
git add .gitattributes
```

### 3. Commit Files
```bash
git add .
git commit -m "Initial commit - AgroNity backend"
```

### 4. Push to GitHub
- [ ] Create repo: https://github.com/new (name: agronity-backend)
```bash
git remote add origin https://github.com/YOUR_USERNAME/agronity-backend.git
git branch -M main
git push -u origin main
```

### 5. Deploy on Render
- [ ] Go to https://render.com/dashboard
- [ ] Click "New +" → "Web Service"
- [ ] Connect GitHub repository
- [ ] Settings:
  - Name: agronity-backend
  - Build: `pip install -r requirements.txt`
  - Start: `gunicorn app:app`
  - Plan: Free
- [ ] Click "Create Web Service"
- [ ] Wait for deployment (5-10 min)
- [ ] Copy URL: `https://agronity-backend-XXXX.onrender.com`

---

## 🌐 FRONTEND DEPLOYMENT

### 1. Update API URL
- [ ] Edit `frontend/config.js`
- [ ] Replace `http://localhost:5000` with Render URL

### 2. Create Frontend Repo
```bash
cd frontend
git init
git add .
git commit -m "AgroNity frontend"
```

### 3. Push to GitHub
- [ ] Create repo: https://github.com/new (name: agronity-frontend)
```bash
git remote add origin https://github.com/YOUR_USERNAME/agronity-frontend.git
git branch -M main
git push -u origin main
```

### 4. Enable GitHub Pages
- [ ] Go to repo Settings
- [ ] Pages → Source → "main" branch → Save
- [ ] Wait 2-3 minutes
- [ ] Access: `https://YOUR_USERNAME.github.io/agronity-frontend/`

---

## 🧪 TESTING

### Backend
- [ ] Visit: `https://your-backend.onrender.com/models`
- [ ] Should return JSON with model status

### Frontend
- [ ] Visit your GitHub Pages URL
- [ ] Test voice input
- [ ] Test crop analysis
- [ ] Test image upload

---

## 🎯 Final URLs

**Backend**: ___________________________________

**Frontend**: ___________________________________

---

## 📝 Notes

- First request to Render may take 30s (cold start)
- Free tier sleeps after 15 min inactivity
- Git LFS required for model files
- CORS already enabled in Flask app
