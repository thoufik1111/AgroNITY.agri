"""
Test script to verify agri_ml model integration for yield and feasibility outputs
"""
import agronity_test as ag

print("="*60)
print("AGRI ML MODEL INTEGRATION TEST")
print("="*60)

# Load models and data
print("\n1. Loading models...")
models = ag.load_models()

print("\n2. Loading datasets...")
data_df = ag.load_data()
agri_ml_data_df = ag.load_agri_ml_regional_data()

# Test cases
test_cases = [
    {
        "crop": "Paddy",
        "district": "Sangrur",
        "area": "2",
        "soil": "Alluvial",
        "model": "agri_ml"
    },
    {
        "crop": "Wheat",
        "district": "Ludhiana",
        "area": "3",
        "soil": "Loamy",
        "model": "agri_ml"
    },
    {
        "crop": "Rice",
        "district": "Thanjavur",
        "area": "2.5",
        "soil": "Clay",
        "model": "agri_ml"
    }
]

print("\n3. Testing agri_ml model predictions...")
print("="*60)

for i, test in enumerate(test_cases, 1):
    print(f"\nTest Case {i}:")
    print(f"  Crop: {test['crop']}")
    print(f"  District: {test['district']}")
    print(f"  Area: {test['area']} acres")
    print(f"  Soil: {test['soil']}")
    print(f"  Model: {test['model']}")
    print("-"*60)
    
    # Use agri_ml_data_df for agri_ml model
    data = agri_ml_data_df if test['model'] == 'agri_ml' else data_df
    
    result = ag.analyze_feasibility(
        models, 
        data,
        test['crop'],
        test['district'],
        test['area'],
        test['soil'],
        use_model=test['model']
    )
    
    print(f"\n  Results:")
    if result.get('feasible'):
        print(f"    [OK] Feasible: YES")
        print(f"    Model Used: {result.get('model_used', 'N/A')}")
        print(f"    Expected Yield: {result.get('expected_yield_tpha', 0):.2f} tons/ha")
        print(f"    Yield %: {result.get('yield_percentage', 0):.2f}%")
        print(f"    Profit: Rs.{result.get('profit_rs', 0):,.2f}")
        print(f"    Total Revenue: Rs.{result.get('total_revenue_rs', 0):,.2f}")
        print(f"    Mandi Price: Rs.{result.get('mandi_price_rs_per_quintal', 0):.2f}/quintal")
        print(f"    Probability: {result.get('probability', 0):.2%}")
    else:
        print(f"    [FAIL] Feasible: NO")
        print(f"    Model Used: {result.get('model_used', 'N/A')}")
        if 'error' in result:
            print(f"    Error: {result['error']}")
        if 'reasons' in result:
            print(f"    Reasons: {', '.join(result['reasons'])}")

print("\n" + "="*60)
print("TEST COMPLETED")
print("="*60)

# Summary
print("\nSUMMARY:")
print(f"  - Sklearn models loaded: {models['sklearn']['preprocessor'] is not None}")
print(f"  - Agri ML model loaded: {models['agri_ml'] is not None}")
print(f"  - Keras CNN model loaded: {models['keras_cnn'] is not None}")
print(f"  - Main dataset rows: {len(data_df) if data_df is not None else 0}")
print(f"  - Regional dataset rows: {len(agri_ml_data_df) if agri_ml_data_df is not None else 0}")

if models['agri_ml'] is not None:
    print("\n[OK] AGRI ML MODEL IS PROPERLY INTEGRATED!")
    print("   The model now provides:")
    print("   - Expected yield (tons/ha)")
    print("   - Profit calculations (Rs.)")
    print("   - Revenue projections")
    print("   - Feasibility probability")
else:
    print("\n[WARNING] AGRI ML MODEL NOT LOADED")
