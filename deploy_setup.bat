@echo off
echo ========================================
echo AgroNity Deployment Setup
echo ========================================
echo.

echo Step 1: Installing Git LFS...
git lfs install
echo.

echo Step 2: Tracking large files...
git lfs track "*.pkl"
git lfs track "*.h5"
git lfs track "*.joblib"
echo.

echo Step 3: Initializing Git repository...
git init
echo.

echo Step 4: Adding files...
git add .
echo.

echo Step 5: Creating initial commit...
git commit -m "Initial commit - AgroNity backend with ML models"
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Create GitHub repository: agronity-backend
echo 2. Run: git remote add origin https://github.com/YOUR_USERNAME/agronity-backend.git
echo 3. Run: git push -u origin main
echo 4. Deploy on Render.com
echo.
pause
