#!/usr/bin/env python3
"""
Deployment script for Product Purchase Predictor
Prepares the project for GitHub deployment
"""

import os
import shutil
import subprocess
import sys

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

def create_deployment_package():
    """Create a clean deployment package"""
    print("📦 Creating deployment package...")
    
    # Create deploy directory
    deploy_dir = "deploy"
    if os.path.exists(deploy_dir):
        shutil.rmtree(deploy_dir)
    os.makedirs(deploy_dir)
    
    # Files to include
    files_to_copy = [
        'app.py',
        'data_generator.py',
        'train_models.py',
        'test_models.py',
        'requirements.txt',
        'README.md',
        'PROJECT_SUMMARY.md',
        'model_analysis.ipynb'
    ]
    
    # Directories to include
    dirs_to_copy = [
        'templates',
        'static',
        'models',
        'data'
    ]
    
    # Copy files
    for file in files_to_copy:
        if os.path.exists(file):
            shutil.copy2(file, deploy_dir)
            print(f"  ✅ Copied {file}")
    
    # Copy directories
    for dir_name in dirs_to_copy:
        if os.path.exists(dir_name):
            shutil.copytree(dir_name, os.path.join(deploy_dir, dir_name))
            print(f"  ✅ Copied {dir_name}/")
    
    # Create .gitignore for deployment
    deploy_gitignore = os.path.join(deploy_dir, '.gitignore')
    with open(deploy_gitignore, 'w') as f:
        f.write("""# Deployment specific ignores
__pycache__/
*.pyc
.env
.venv/
""")
    
    print(f"✅ Deployment package created in '{deploy_dir}/'")
    return True

def git_commands():
    """Run git commands for deployment"""
    commands = [
        ("git add .", "Adding all files to git"),
        ("git commit -m 'Update project for deployment'", "Committing changes"),
        ("git push origin main", "Pushing to GitHub")
    ]
    
    for command, description in commands:
        if not run_command(command, description):
            return False
    
    return True

def main():
    """Main deployment function"""
    print("🚀 Product Purchase Predictor - Deployment Preparation")
    print("=" * 60)
    
    # Check if git is initialized
    if not os.path.exists('.git'):
        print("❌ Git repository not found!")
        print("Please initialize git and connect to your GitHub repository first.")
        return False
    
    # Create deployment package
    if not create_deployment_package():
        return False
    
    # Ask user if they want to commit and push
    response = input("\n🚀 Do you want to commit and push to GitHub now? (y/n): ").lower()
    if response in ['y', 'yes']:
        if not git_commands():
            print("\n❌ Git operations failed. Please check your git configuration.")
            return False
        print("\n🎉 Successfully pushed to GitHub!")
    else:
        print("\n📋 Deployment package created. You can manually commit and push when ready.")
    
    print("\n📋 Next steps:")
    print("1. Go to your GitHub repository")
    print("2. Go to Settings → Pages")
    print("3. Set source to 'Deploy from a branch'")
    print("4. Select 'gh-pages' branch and '/ (root)' folder")
    print("5. Click Save")
    print("6. Your app will be available at: https://yourusername.github.io/repository-name")
    
    return True

if __name__ == "__main__":
    main()
