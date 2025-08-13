#!/usr/bin/env python3
"""
Setup script for Product Purchase Predictor
Automates the entire setup process
"""

import os
import subprocess
import sys
import time

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed!")
        print(f"Error: {e.stderr}")
        return False

def check_dependencies():
    """Check if required packages are installed"""
    print("🔍 Checking dependencies...")
    required_packages = [
        'pandas', 'numpy', 'scikit-learn', 'flask', 
        'matplotlib', 'seaborn', 'plotly', 'joblib'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ Missing packages: {', '.join(missing_packages)}")
        print("Installing missing packages...")
        if not run_command("pip install -r requirements.txt", "Installing dependencies"):
            return False
    else:
        print("✅ All required packages are installed!")
    
    return True

def create_directories():
    """Create necessary directories"""
    print("📁 Creating directories...")
    directories = ['data', 'models', 'static']
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
    print("✅ Directories created!")
    return True

def generate_data():
    """Generate synthetic data"""
    if not run_command("python data_generator.py", "Generating synthetic data"):
        return False
    return True

def train_models():
    """Train machine learning models"""
    if not run_command("python train_models.py", "Training ML models"):
        return False
    return True

def start_application():
    """Start the Flask application"""
    print("\n🚀 Starting Flask application...")
    print("The application will be available at: http://localhost:5000")
    print("Press Ctrl+C to stop the application")
    
    try:
        subprocess.run(["python", "app.py"], check=True)
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to start application: {e}")
        return False
    
    return True

def main():
    """Main setup function"""
    print("🎯 Product Purchase Predictor - Setup")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required!")
        sys.exit(1)
    
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    
    # Setup steps
    steps = [
        (check_dependencies, "Checking dependencies"),
        (create_directories, "Creating directories"),
        (generate_data, "Generating data"),
        (train_models, "Training models")
    ]
    
    for step_func, step_name in steps:
        if not step_func():
            print(f"\n❌ Setup failed at: {step_name}")
            sys.exit(1)
    
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. The Flask application is ready to run")
    print("2. Run 'python app.py' to start the web interface")
    print("3. Open http://localhost:5000 in your browser")
    print("4. Use the prediction form to test the models")
    
    # Ask if user wants to start the application
    response = input("\n🚀 Would you like to start the application now? (y/n): ").lower()
    if response in ['y', 'yes']:
        start_application()
    else:
        print("\n👋 Setup complete! Run 'python app.py' when you're ready to start.")

if __name__ == "__main__":
    main()
