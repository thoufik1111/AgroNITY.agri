@echo off
echo ========================================
echo AgroNity - Smart Git Push
echo ========================================
echo.

echo Checking repository status...
git status
echo.

echo Option 1: Push everything (may take 10-15 minutes)
echo Option 2: Push code only, models separately
echo.
set /p choice="Enter choice (1 or 2): "

if "%choice%"=="1" (
    echo.
    echo Pushing all files with LFS...
    echo This will take time due to 317MB models
    echo.
    git push -u origin main --force --progress
    echo.
    echo Done!
) else (
    echo.
    echo Creating lightweight deployment...
    
    REM Temporarily ignore models
    echo models/ >> .gitignore
    echo *.pkl >> .gitignore
    echo *.h5 >> .gitignore
    echo *.joblib >> .gitignore
    
    git add .gitignore
    git commit -m "Lightweight deployment - models excluded"
    git push origin main --force
    
    echo.
    echo ========================================
    echo Code pushed successfully!
    echo ========================================
    echo.
    echo Next: Upload models to cloud storage
    echo Or: Deploy on Render and upload models via dashboard
)

pause
