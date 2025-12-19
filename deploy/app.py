from flask import Flask, render_template, request, jsonify, redirect, url_for
import joblib
import pandas as pd
import numpy as np
import os
import plotly.graph_objs as go
import plotly.utils
import json
from datetime import datetime

app = Flask(__name__)

# Global variables for models and preprocessing
models = {}
scaler = None
label_encoder = None

def load_models():
    """Load trained models and preprocessing objects"""
    global models, scaler, label_encoder
    
    try:
        models['logistic_regression'] = joblib.load('models/logistic_regression.pkl')
        models['decision_tree'] = joblib.load('models/decision_tree.pkl')
        scaler = joblib.load('models/scaler.pkl')
        label_encoder = joblib.load('models/label_encoder.pkl')
        return True
    except Exception as e:
        print(f"Error loading models: {e}")
        return False

def predict_purchase_likelihood(input_data, model_name):
    """Make prediction using the specified model"""
    try:
        # Prepare input data
        features = ['time_spent', 'age', 'gender_encoded', 'ads_clicked', 'previous_purchases']
        
        # Encode gender
        gender_encoded = label_encoder.transform([input_data['gender']])[0]
        
        # Create feature array
        X = np.array([[
            input_data['time_spent'],
            input_data['age'],
            gender_encoded,
            input_data['ads_clicked'],
            input_data['previous_purchases']
        ]])
        
        # Scale features
        X_scaled = scaler.transform(X)
        
        # Make prediction
        model = models[model_name]
        prediction = model.predict(X_scaled)[0]
        probability = model.predict_proba(X_scaled)[0]
        
        return {
            'prediction': int(prediction),
            'probability': float(probability[1]),  # Probability of purchase
            'confidence': float(max(probability))
        }
    except Exception as e:
        print(f"Prediction error: {e}")
        return None

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/predict', methods=['GET', 'POST'])
def predict():
    """Prediction page"""
    if request.method == 'POST':
        try:
            # Get form data
            input_data = {
                'time_spent': float(request.form['time_spent']),
                'age': int(request.form['age']),
                'gender': request.form['gender'],
                'ads_clicked': int(request.form['ads_clicked']),
                'previous_purchases': int(request.form['previous_purchases']),
                'model': request.form['model']
            }
            
            # Validate input
            if (input_data['time_spent'] < 0 or input_data['age'] < 18 or 
                input_data['age'] > 100 or input_data['ads_clicked'] < 0 or 
                input_data['previous_purchases'] < 0):
                return render_template('predict.html', error="Invalid input values")
            
            # Make prediction
            result = predict_purchase_likelihood(input_data, input_data['model'])
            
            if result:
                return render_template('predict.html', 
                                    prediction=result, 
                                    input_data=input_data,
                                    success=True)
            else:
                return render_template('predict.html', error="Prediction failed")
                
        except Exception as e:
            return render_template('predict.html', error=f"Error: {str(e)}")
    
    return render_template('predict.html')

@app.route('/api/predict', methods=['POST'])
def api_predict():
    """API endpoint for predictions"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['time_spent', 'age', 'gender', 'ads_clicked', 'previous_purchases', 'model']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing field: {field}'}), 400
        
        # Make prediction
        result = predict_purchase_likelihood(data, data['model'])
        
        if result:
            return jsonify({
                'success': True,
                'prediction': result,
                'timestamp': datetime.now().isoformat()
            })
        else:
            return jsonify({'error': 'Prediction failed'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/dashboard')
def dashboard():
    """Dashboard with model performance and insights"""
    try:
        # Load data for visualization
        data = pd.read_csv('data/product_purchase_data.csv')
        
        # Basic statistics
        stats = {
            'total_samples': len(data),
            'purchase_rate': f"{data['purchase_likelihood'].mean()*100:.1f}%",
            'avg_time_spent': f"{data['time_spent'].mean():.1f} seconds",
            'avg_age': f"{data['age'].mean():.1f} years",
            'avg_ads_clicked': f"{data['ads_clicked'].mean():.1f}",
            'avg_previous_purchases': f"{data['previous_purchases'].mean():.1f}"
        }
        
        # Create visualizations
        charts = create_dashboard_charts(data)
        
        return render_template('dashboard.html', stats=stats, charts=charts)
    except Exception as e:
        print(f"Dashboard error: {e}")
        return render_template('dashboard.html', error=str(e), stats={}, charts={})

def create_dashboard_charts(data):
    """Create charts for dashboard"""
    charts = {}
    
    # Purchase distribution
    purchase_counts = data['purchase_likelihood'].value_counts()
    charts['purchase_distribution'] = {
        'labels': ['No Purchase', 'Purchase'],
        'values': [int(purchase_counts[0]), int(purchase_counts[1])],
        'colors': ['#ff6b6b', '#4ecdc4']
    }
    
    # Age distribution by purchase
    age_purchase = data.groupby('purchase_likelihood')['age'].mean()
    charts['age_purchase'] = {
        'labels': ['No Purchase', 'Purchase'],
        'values': [float(age_purchase[0]), float(age_purchase[1])],
        'colors': ['#ff6b6b', '#4ecdc4']
    }
    
    # Time spent vs purchase
    time_purchase = data.groupby('purchase_likelihood')['time_spent'].mean()
    charts['time_purchase'] = {
        'labels': ['No Purchase', 'Purchase'],
        'values': [float(time_purchase[0]), float(time_purchase[1])],
        'colors': ['#ff6b6b', '#4ecdc4']
    }
    
    return charts

@app.route('/about')
def about():
    """About page"""
    return render_template('about.html')

@app.route('/contact')
def contact():
    """Contact page"""
    return render_template('contact.html')

@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('500.html'), 500

if __name__ == '__main__':
    # Load models before starting the app
    if load_models():
        print("Models loaded successfully!")
        app.run(debug=True, host='0.0.0.0', port=5000)
    else:
        print("Failed to load models. Please train the models first.")
        print("Run: python train_models.py")
