import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
import joblib

def generate_synthetic_data(n_samples=1000):
    """
    Generate synthetic data for Product Purchase Likelihood prediction
    """
    np.random.seed(42)
    
    # Generate features
    time_spent = np.random.exponential(scale=300, size=n_samples)  # Time in seconds
    age = np.random.normal(35, 12, n_samples).clip(18, 70)
    gender = np.random.choice(['Male', 'Female'], size=n_samples, p=[0.48, 0.52])
    ads_clicked = np.random.poisson(lam=3, size=n_samples)
    previous_purchases = np.random.poisson(lam=2, size=n_samples)
    
    # Create target variable with some logical relationships
    # Higher time spent, more ads clicked, and previous purchases increase likelihood
    purchase_prob = (
        0.1 +  # Base probability
        0.0003 * time_spent +  # More time = higher chance
        0.02 * ads_clicked +   # More ads clicked = higher chance
        0.15 * previous_purchases +  # Previous purchases = higher chance
        0.01 * (age - 35) +    # Age effect
        np.random.normal(0, 0.1, n_samples)  # Random noise
    )
    
    # Convert to binary
    purchase_likelihood = (purchase_prob > 0.5).astype(int)
    
    # Create DataFrame
    data = pd.DataFrame({
        'time_spent': time_spent,
        'age': age,
        'gender': gender,
        'ads_clicked': ads_clicked,
        'previous_purchases': previous_purchases,
        'purchase_likelihood': purchase_likelihood
    })
    
    return data

def preprocess_data(data):
    """
    Preprocess the data for ML model training
    """
    # Encode categorical variables
    le = LabelEncoder()
    data['gender_encoded'] = le.fit_transform(data['gender'])
    
    # Select features
    features = ['time_spent', 'age', 'gender_encoded', 'ads_clicked', 'previous_purchases']
    X = data[features]
    y = data['purchase_likelihood']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    return X_train_scaled, X_test_scaled, y_train, y_test, scaler, le

def save_data_and_models():
    """
    Generate data, train models, and save everything
    """
    print("Generating synthetic data...")
    data = generate_synthetic_data(2000)
    
    print("Preprocessing data...")
    X_train, X_test, y_train, y_test, scaler, le = preprocess_data(data)
    
    # Save the data
    data.to_csv('data/product_purchase_data.csv', index=False)
    print(f"Data saved with {len(data)} samples")
    
    # Save preprocessing objects
    joblib.dump(scaler, 'models/scaler.pkl')
    joblib.dump(le, 'models/label_encoder.pkl')
    
    print("Data generation and preprocessing completed!")
    print(f"Training set size: {len(X_train)}")
    print(f"Test set size: {len(X_test)}")
    
    return data, X_train, X_test, y_train, y_test, scaler, le

if __name__ == "__main__":
    # Create directories if they don't exist
    import os
    os.makedirs('data', exist_ok=True)
    os.makedirs('models', exist_ok=True)
    
    # Generate and save data
    data, X_train, X_test, y_train, y_test, scaler, le = save_data_and_models()
