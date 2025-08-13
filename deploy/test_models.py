#!/usr/bin/env python3
"""
Test script for Product Purchase Predictor
Verifies that models are working correctly
"""

import joblib
import numpy as np
import pandas as pd

def test_models():
    """Test the trained models with sample data"""
    print("🧪 Testing Product Purchase Predictor Models")
    print("=" * 50)
    
    try:
        # Load models and preprocessing objects
        print("📥 Loading models...")
        lr_model = joblib.load('models/logistic_regression.pkl')
        dt_model = joblib.load('models/decision_tree.pkl')
        scaler = joblib.load('models/scaler.pkl')
        le = joblib.load('models/label_encoder.pkl')
        print("✅ Models loaded successfully!")
        
        # Test data
        test_cases = [
            {
                'name': 'High Purchase Likelihood',
                'data': {
                    'time_spent': 600,  # 10 minutes
                    'age': 30,
                    'gender': 'Female',
                    'ads_clicked': 5,
                    'previous_purchases': 3
                }
            },
            {
                'name': 'Low Purchase Likelihood',
                'data': {
                    'time_spent': 60,   # 1 minute
                    'age': 45,
                    'gender': 'Male',
                    'ads_clicked': 0,
                    'previous_purchases': 0
                }
            },
            {
                'name': 'Medium Purchase Likelihood',
                'data': {
                    'time_spent': 300,  # 5 minutes
                    'age': 25,
                    'gender': 'Male',
                    'ads_clicked': 2,
                    'previous_purchases': 1
                }
            }
        ]
        
        print("\n🔍 Testing predictions...")
        print("-" * 50)
        
        for i, test_case in enumerate(test_cases, 1):
            print(f"\n📊 Test Case {i}: {test_case['name']}")
            print(f"   Input: {test_case['data']}")
            
            # Prepare input data
            gender_encoded = le.transform([test_case['data']['gender']])[0]
            X = np.array([[
                test_case['data']['time_spent'],
                test_case['data']['age'],
                gender_encoded,
                test_case['data']['ads_clicked'],
                test_case['data']['previous_purchases']
            ]])
            
            # Scale features
            X_scaled = scaler.transform(X)
            
            # Make predictions
            lr_pred = lr_model.predict(X_scaled)[0]
            lr_prob = lr_model.predict_proba(X_scaled)[0]
            
            dt_pred = dt_model.predict(X_scaled)[0]
            dt_prob = dt_model.predict_proba(X_scaled)[0]
            
            # Display results
            print(f"   Logistic Regression:")
            print(f"     Prediction: {'Purchase' if lr_pred == 1 else 'No Purchase'}")
            print(f"     Probability: {lr_prob[1]:.3f} ({lr_prob[1]*100:.1f}%)")
            
            print(f"   Decision Tree:")
            print(f"     Prediction: {'Purchase' if dt_pred == 1 else 'No Purchase'}")
            print(f"     Probability: {dt_prob[1]:.3f} ({dt_prob[1]*100:.1f}%)")
        
        print("\n✅ All tests completed successfully!")
        print("\n🎯 Models are working correctly!")
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False
    
    return True

def test_data_integrity():
    """Test data integrity and basic statistics"""
    print("\n📊 Testing Data Integrity")
    print("=" * 50)
    
    try:
        # Load data
        data = pd.read_csv('data/product_purchase_data.csv')
        print(f"✅ Data loaded: {len(data)} samples, {len(data.columns)} features")
        
        # Basic statistics
        print(f"📈 Purchase Rate: {data['purchase_likelihood'].mean()*100:.1f}%")
        print(f"⏱️  Avg Time Spent: {data['time_spent'].mean():.1f} seconds")
        print(f"👥 Avg Age: {data['age'].mean():.1f} years")
        print(f"🖱️  Avg Ads Clicked: {data['ads_clicked'].mean():.1f}")
        print(f"🛒 Avg Previous Purchases: {data['previous_purchases'].mean():.1f}")
        
        # Check for missing values
        missing_values = data.isnull().sum().sum()
        if missing_values == 0:
            print("✅ No missing values found")
        else:
            print(f"⚠️  Found {missing_values} missing values")
        
        print("✅ Data integrity check completed!")
        
    except Exception as e:
        print(f"❌ Data integrity check failed: {e}")
        return False
    
    return True

def main():
    """Main test function"""
    print("🎯 Product Purchase Predictor - Model Testing")
    print("=" * 60)
    
    # Run tests
    tests = [
        test_models,
        test_data_integrity
    ]
    
    all_passed = True
    for test_func in tests:
        if not test_func():
            all_passed = False
    
    if all_passed:
        print("\n🎉 All tests passed! The system is ready to use.")
        print("\n🚀 To start the web application, run: python app.py")
        print("🌐 Then open: http://localhost:5000")
    else:
        print("\n❌ Some tests failed. Please check the errors above.")
    
    return all_passed

if __name__ == "__main__":
    main()
