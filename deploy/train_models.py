import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import cross_val_score, GridSearchCV
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
import os

def load_data():
    """
    Load the preprocessed data
    """
    data = pd.read_csv('data/product_purchase_data.csv')
    
    # Encode gender
    from sklearn.preprocessing import LabelEncoder
    le = LabelEncoder()
    data['gender_encoded'] = le.fit_transform(data['gender'])
    
    # Select features
    features = ['time_spent', 'age', 'gender_encoded', 'ads_clicked', 'previous_purchases']
    X = data[features]
    y = data['purchase_likelihood']
    
    # Split data
    from sklearn.model_selection import train_test_split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Scale features
    from sklearn.preprocessing import StandardScaler
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    return X_train_scaled, X_test_scaled, y_train, y_test, scaler, le, features

def train_logistic_regression(X_train, y_train, X_test, y_test):
    """
    Train Logistic Regression model
    """
    print("Training Logistic Regression...")
    
    # Hyperparameter tuning
    param_grid = {
        'C': [0.001, 0.01, 0.1, 1, 10, 100],
        'penalty': ['l1', 'l2'],
        'solver': ['liblinear', 'saga']
    }
    
    lr = LogisticRegression(random_state=42, max_iter=1000)
    grid_search = GridSearchCV(lr, param_grid, cv=5, scoring='accuracy', n_jobs=-1)
    grid_search.fit(X_train, y_train)
    
    best_lr = grid_search.best_estimator_
    print(f"Best parameters: {grid_search.best_params_}")
    
    # Cross-validation score
    cv_scores = cross_val_score(best_lr, X_train, y_train, cv=5)
    print(f"Cross-validation accuracy: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")
    
    # Test predictions
    y_pred = best_lr.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Test accuracy: {accuracy:.4f}")
    
    # Classification report
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    return best_lr, y_pred

def train_decision_tree(X_train, y_train, X_test, y_test):
    """
    Train Decision Tree model
    """
    print("\nTraining Decision Tree...")
    
    # Hyperparameter tuning
    param_grid = {
        'max_depth': [3, 5, 7, 10, None],
        'min_samples_split': [2, 5, 10],
        'min_samples_leaf': [1, 2, 4],
        'criterion': ['gini', 'entropy']
    }
    
    dt = DecisionTreeClassifier(random_state=42)
    grid_search = GridSearchCV(dt, param_grid, cv=5, scoring='accuracy', n_jobs=-1)
    grid_search.fit(X_train, y_train)
    
    best_dt = grid_search.best_estimator_
    print(f"Best parameters: {grid_search.best_params_}")
    
    # Cross-validation score
    cv_scores = cross_val_score(best_dt, X_train, y_train, cv=5)
    print(f"Cross-validation accuracy: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")
    
    # Test predictions
    y_pred = best_dt.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Test accuracy: {accuracy:.4f}")
    
    # Classification report
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    return best_dt, y_pred

def plot_feature_importance(model, feature_names, model_name):
    """
    Plot feature importance for the model
    """
    plt.figure(figsize=(10, 6))
    
    if hasattr(model, 'feature_importances_'):
        # Decision Tree
        importances = model.feature_importances_
        title = f"{model_name} - Feature Importance"
    else:
        # Logistic Regression
        importances = np.abs(model.coef_[0])
        title = f"{model_name} - Feature Coefficients (Absolute Values)"
    
    # Create DataFrame for plotting
    feature_importance_df = pd.DataFrame({
        'feature': feature_names,
        'importance': importances
    }).sort_values('importance', ascending=True)
    
    # Plot
    plt.barh(range(len(feature_importance_df)), feature_importance_df['importance'])
    plt.yticks(range(len(feature_importance_df)), feature_importance_df['feature'])
    plt.xlabel('Importance')
    plt.title(title)
    plt.tight_layout()
    
    # Save plot
    os.makedirs('static', exist_ok=True)
    plt.savefig(f'static/{model_name.lower().replace(" ", "_")}_feature_importance.png', 
                dpi=300, bbox_inches='tight')
    plt.close()

def plot_confusion_matrix(y_true, y_pred, model_name):
    """
    Plot confusion matrix
    """
    cm = confusion_matrix(y_true, y_pred)
    
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                xticklabels=['No Purchase', 'Purchase'],
                yticklabels=['No Purchase', 'Purchase'])
    plt.title(f'{model_name} - Confusion Matrix')
    plt.ylabel('True Label')
    plt.xlabel('Predicted Label')
    plt.tight_layout()
    
    # Save plot
    plt.savefig(f'static/{model_name.lower().replace(" ", "_")}_confusion_matrix.png', 
                dpi=300, bbox_inches='tight')
    plt.close()

def main():
    """
    Main function to train and evaluate models
    """
    print("Loading data...")
    X_train, X_test, y_train, y_test, scaler, le, features = load_data()
    
    # Train Logistic Regression
    lr_model, lr_pred = train_logistic_regression(X_train, y_train, X_test, y_test)
    
    # Train Decision Tree
    dt_model, dt_pred = train_decision_tree(X_train, y_train, X_test, y_test)
    
    # Plot feature importance
    plot_feature_importance(lr_model, features, "Logistic Regression")
    plot_feature_importance(dt_model, features, "Decision Tree")
    
    # Plot confusion matrices
    plot_confusion_matrix(y_test, lr_pred, "Logistic Regression")
    plot_confusion_matrix(y_test, dt_pred, "Decision Tree")
    
    # Save models
    print("\nSaving models...")
    joblib.dump(lr_model, 'models/logistic_regression.pkl')
    joblib.dump(dt_model, 'models/decision_tree.pkl')
    
    # Save preprocessing objects
    joblib.dump(scaler, 'models/scaler.pkl')
    joblib.dump(le, 'models/label_encoder.pkl')
    
    print("All models and preprocessing objects saved successfully!")
    
    # Model comparison
    print("\n" + "="*50)
    print("MODEL COMPARISON")
    print("="*50)
    print(f"Logistic Regression Test Accuracy: {accuracy_score(y_test, lr_pred):.4f}")
    print(f"Decision Tree Test Accuracy: {accuracy_score(y_test, dt_pred):.4f}")
    
    # Determine best model
    if accuracy_score(y_test, lr_pred) > accuracy_score(y_test, dt_pred):
        best_model = "Logistic Regression"
        best_accuracy = accuracy_score(y_test, lr_pred)
    else:
        best_model = "Decision Tree"
        best_accuracy = accuracy_score(y_test, dt_pred)
    
    print(f"\nBest Model: {best_model} with accuracy: {best_accuracy:.4f}")

if __name__ == "__main__":
    main()
