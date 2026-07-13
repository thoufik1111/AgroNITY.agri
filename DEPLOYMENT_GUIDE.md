# 🚀 AgroNity Deployment Guide

## 📦 Project Structure
```
Backend (Render) - Flask API + ML Models
Frontend (GitHub Pages/Netlify) - HTML/CSS/JS
```

---

## 🔧 PART 1: Backend Deployment (Render.com)

### Step 1: Install Git LFS
```bash
# Download from: https://git-lfs.github.com/
git lfs install
```

### Step 2: Initialize Git Repository
```bash
cd "c:\Users\Mohammed thoufik\OneDrive\Desktop\Micro projects\SIH2025\AgroNITY\AgroNity-Model-main"

git init
git lfs track "*.pkl"
git lfs track "*.h5"
git lfs track "*.joblib"
```

### Step 3: Commit Files
```bash
git add .
git commit -m "Initial commit - AgroNity backend"
```

### Step 4: Push to GitHub
```bash
# Create new repo on GitHub: agronity-backend
git remote add origin https://github.com/YOUR_USERNAME/agronity-backend.git
git branch -M main
git push -u origin main
```

### Step 5: Deploy on Render
1. Go to https://render.com
2. Sign up/Login with GitHub
3. Click "New +" → "Web Service"
4. Connect your `agronity-backend` repository
5. Configure:
   - **Name**: agronity-backend
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Instance Type**: Free
6. Click "Create Web Service"
7. Wait 5-10 minutes for deployment
8. Copy your URL: `https://agronity-backend.onrender.com`

---

## 🌐 PART 2: Frontend Deployment (GitHub Pages)

### Step 1: Update API URL
Edit `frontend/config.js`:
```javascript
const API_CONFIG = {
    BASE_URL: 'https://agronity-backend.onrender.com',  // Your Render URL
    ...
};
```

### Step 2: Create Frontend Repository
```bash
cd frontend
git init
git add .
git commit -m "AgroNity frontend"
```

### Step 3: Push to GitHub
```bash
# Create new repo on GitHub: agronity-frontend
git remote add origin https://github.com/YOUR_USERNAME/agronity-frontend.git
git branch -M main
git push -u origin main
```

### Step 4: Enable GitHub Pages
1. Go to repository Settings
2. Pages → Source → "main" branch
3. Save
4. Access at: `https://YOUR_USERNAME.github.io/agronity-frontend/`

---

## ⚡ Quick Commands

### Backend
```bash
# Test locally
python app.py

# Check models loaded
curl http://localhost:5000/models
```

### Frontend
```bash
# Test locally (needs live server)
# Use VS Code Live Server extension
# Or: python -m http.server 8000
```

---

## 🔍 Troubleshooting

### Backend Issues
- **Models not loading**: Check Git LFS pushed correctly
- **500 errors**: Check Render logs
- **Timeout**: Free tier sleeps after 15min (30s cold start)

### Frontend Issues
- **CORS errors**: Backend must have `flask-cors` enabled ✅
- **API not responding**: Check Render URL in config.js
- **404 errors**: Ensure GitHub Pages is enabled

---

## 📊 File Sizes
- Total: 355 MB
- Models: 283 MB (Git LFS)
- Code: 72 MB

---

## ✅ Deployment Checklist

### Backend
- [ ] Git LFS installed
- [ ] Large files tracked
- [ ] Pushed to GitHub
- [ ] Deployed on Render
- [ ] API responding

### Frontend
- [ ] config.js updated with Render URL
- [ ] Pushed to GitHub
- [ ] GitHub Pages enabled
- [ ] Site accessible

---

## 🎯 Final URLs

**Backend API**: `https://your-app.onrender.com`
**Frontend**: `https://your-username.github.io/agronity-frontend/`

---

## 💡 Alternative: Deploy Both Together

If you prefer single deployment:
1. Keep frontend files in root
2. Deploy entire project to Render
3. Access at: `https://your-app.onrender.com/`

---

## 📞 Support

Issues? Check:
1. Render logs: Dashboard → Logs
2. Browser console: F12 → Console
3. Network tab: F12 → Network
