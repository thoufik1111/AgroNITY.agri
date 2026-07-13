# Quick Reference: Using Agri ML Model

## ✅ Model Status
**INTEGRATED** - The agri_ml model is now the default model providing actual yield and profit outputs.

## 🚀 Quick Start

### 1. Start Server
```bash
cd "C:\Users\Mohammed thoufik\OneDrive\Desktop\Micro projects\SIH2025\AgroNITY\AgroNity-Model-main"
python app.py
```

### 2. Test Integration
```bash
python test_agri_ml_integration.py
```

## 📊 Example Usage

### Working Example (Sangrur, Punjab)
```json
{
  "crop": "Paddy",
  "district": "Sangrur",
  "area": "2",
  "soil": "Alluvial"
}
```

**Output:**
- Expected Yield: 46.63 tons/ha
- Profit: Rs. 546,357
- Feasibility: 90.62%

## 🗺️ Supported Combinations

### Punjab (Sample)
| District | Soil Types Available |
|----------|---------------------|
| Sangrur | Alluvial, Loam, Sandy Loam, Clay |
| Ludhiana | Clay, Loam, Alluvial, Sandy Loam |
| Amritsar | Clay, Loam, Sandy Loam, Calcareous |
| Patiala | Loam, Sandy Loam, Clay, Calcareous |

### Tamil Nadu (Sample)
| District | Soil Types Available |
|----------|---------------------|
| Thanjavur | Clay, Loam, Alluvial |
| Coimbatore | Red Soil, Black Soil, Loam |
| Salem | Red Soil, Black Soil |

## 🔧 Model Selection

### Use Agri ML (Default)
```python
# No need to specify - it's default
result = analyze_feasibility(models, data, crop, district, area, soil)
```

### Explicitly Use Agri ML
```python
result = analyze_feasibility(models, data, crop, district, area, soil, use_model="agri_ml")
```

### Use Sklearn (Fallback)
```python
result = analyze_feasibility(models, data, crop, district, area, soil, use_model="sklearn")
```

## 📈 Output Format

```python
{
    "feasible": True,
    "probability": 0.9062,
    "expected_yield_tpha": 46.63,
    "yield_percentage": 466.28,
    "profit_rs": 546357.43,
    "total_revenue_rs": 570639.43,
    "revenue_1yr_rs": 599171.40,
    "revenue_2yr_rs": 629129.97,
    "mandi_price_rs_per_quintal": 21.00,
    "model_used": "agri_ml"
}
```

## ⚠️ Common Issues

### Issue 1: District Not Found
**Error**: "No data found for 'XYZ' with 'ABC' soil"

**Solutions**:
1. Check spelling of district name
2. Verify soil type name (use exact match)
3. Try different soil type for that district

### Issue 2: Model Not Loading
**Error**: "Agri ML model not loaded"

**Solutions**:
1. Check if `models/agri_ml_model/model/agri_model_compressed.pkl` exists
2. Verify `encoders.pkl` and `columns.json` are present
3. Restart the server

## 📁 File Locations

```
AgroNity-Model-main/
├── agronity_test.py              # Contains _analyze_feasibility_agri_ml()
├── app.py                        # Flask app (uses agri_ml by default)
├── test_agri_ml_integration.py   # Test script
├── AGRI_ML_INTEGRATION_REPORT.md # Full integration report
└── models/
    └── agri_ml_model/
        ├── model/
        │   ├── agri_model_compressed.pkl  # Main model
        │   ├── encoders.pkl               # Encoders
        │   └── columns.json               # Column info
        └── data/
            ├── expanded_punjab_dataset.csv    # 10K records
            └── expanded_tn_dataset.csv        # 10K records
```

## 🎯 Key Features

✅ **Regional Data**: 20,000 records from Punjab + Tamil Nadu  
✅ **Actual Yields**: Real crop production rates  
✅ **Market Prices**: Actual mandi prices  
✅ **Profit Calculation**: Realistic with losses factored in  
✅ **Default Model**: Automatically used for all requests  

## 📞 Need Help?

1. Check `AGRI_ML_INTEGRATION_REPORT.md` for detailed documentation
2. Run `python test_agri_ml_integration.py` to verify setup
3. Check server logs for error messages

---

**Status**: ✅ Production Ready  
**Last Updated**: February 10, 2026
