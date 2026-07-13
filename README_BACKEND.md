# 🌾 AgroNity Backend API

Flask-based agricultural advisory API with ML models for crop analysis.

## 🚀 Quick Deploy to Render

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com)

1. Fork this repository
2. Connect to Render
3. Deploy automatically

## 📡 API Endpoints

### POST /analyze
Analyze crop feasibility
```json
{
  "crop": "rice",
  "district": "Sangrur",
  "area": "2",
  "soil": "Alluvial",
  "model": "agri_ml"
}
```

### POST /analyze_image
Analyze crop image
```json
{
  "filename": "rice.jpg"
}
```

### GET /models
Check available models

## 🛠️ Local Development

```bash
pip install -r requirements.txt
python app.py
```

## 📦 Models (Git LFS)
- Sklearn models: 50MB
- Agri ML model: 150MB
- Keras CNN: 80MB

## 🔗 Frontend
Separate repository: [agronity-frontend](https://github.com/YOUR_USERNAME/agronity-frontend)
