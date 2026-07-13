@echo off
echo ========================================
echo AgroNity - Optimized Git Push
echo ========================================
echo.

echo Step 1: Checking Git LFS status...
git lfs ls-files
echo.

echo Step 2: Pushing code files first (without models)...
git push -u origin main --no-verify
echo.

echo Step 3: Pushing LFS files...
git lfs push origin main --all
echo.

echo ========================================
echo Push Complete!
echo ========================================
echo.
echo Your repository: https://github.com/thoufik1111/AgroNITY.com
echo.
pause
