# Product Purchase Predictor 🚀

A comprehensive Machine Learning solution for predicting customer purchase behavior in e-commerce environments.

## 🎯 Project Overview

This project demonstrates advanced machine learning techniques to predict whether a customer will purchase a product based on their behavior and demographics. It includes both a trained ML model and an interactive web interface.

### Features
- **Binary Classification**: Predict purchase likelihood (Yes/No)
- **Two ML Models**: Logistic Regression and Decision Tree
- **Interactive Web Interface**: Beautiful, responsive design
- **Real-time Predictions**: Instant results with confidence scores
- **Analytics Dashboard**: Comprehensive insights and visualizations
- **RESTful API**: Easy integration with other systems

## 🏗️ Architecture

```
Product Purchase Predictor/
├── data/                          # Data storage
├── models/                        # Trained ML models
├── static/                        # Static assets (charts, images)
├── templates/                     # HTML templates
├── app.py                        # Main Flask application
├── data_generator.py             # Synthetic data generation
├── train_models.py               # Model training script
├── requirements.txt               # Python dependencies
└── README.md                     # Project documentation
```

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Generate Data & Train Models
```bash
# Generate synthetic data
python data_generator.py

# Train ML models
python train_models.py
```

### 3. Run the Web Application
```bash
python app.py
```

### 4. Open Your Browser
Navigate to: `http://localhost:5000`

## 📊 Data Features

| Feature | Description | Range |
|---------|-------------|-------|
| Time Spent | Website engagement duration | 0+ seconds |
| Age | Customer age | 18-100 years |
| Gender | Customer gender | Male/Female |
| Ads Clicked | Number of advertisements clicked | 0+ |
| Previous Purchases | Historical purchase count | 0+ |

## 🤖 Machine Learning Models

### Logistic Regression
- Linear classification with regularization
- Hyperparameter tuning (C, penalty, solver)
- Cross-validation for robust evaluation

### Decision Tree
- Non-linear classification
- Interpretable decision rules
- Hyperparameter optimization (max_depth, min_samples_split, etc.)

## 🌐 Web Interface

### Pages
- **Home**: Project overview and features
- **Predict**: Interactive prediction form
- **Dashboard**: Analytics and insights
- **About**: Technical details and architecture
- **Contact**: Contact form and information

### Features
- Responsive Bootstrap 5 design
- Interactive charts with Chart.js
- Real-time form validation
- Beautiful animations and transitions

## 📈 Model Performance

The models are evaluated using:
- **Accuracy**: Overall prediction correctness
- **Precision**: True positive rate among predictions
- **Recall**: True positive rate among actual positives
- **F1-Score**: Harmonic mean of precision and recall
- **Confusion Matrix**: Detailed classification results

## 🔧 API Endpoints

### Prediction API
```
POST /api/predict
Content-Type: application/json

{
    "time_spent": 300,
    "age": 25,
    "gender": "Male",
    "ads_clicked": 3,
    "previous_purchases": 2,
    "model": "logistic_regression"
}
```

### Response
```json
{
    "success": true,
    "prediction": {
        "prediction": 1,
        "probability": 0.85,
        "confidence": 0.85
    },
    "timestamp": "2024-01-01T12:00:00"
}
```

## 🛠️ Technology Stack

- **Backend**: Python, Flask, Scikit-learn
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Charts**: Chart.js, Matplotlib, Seaborn
- **Data Processing**: Pandas, NumPy
- **Model Persistence**: Joblib

## 📁 File Structure

```
templates/
├── base.html          # Base template with navigation
├── index.html         # Homepage
├── predict.html       # Prediction form
├── dashboard.html     # Analytics dashboard
├── about.html         # About page
├── contact.html       # Contact page
├── 404.html          # Error page
└── 500.html          # Server error page
```

## 🚀 Deployment

### Local Development
```bash
python app.py
```

### Production (Gunicorn)
```bash
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Docker (Optional)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

## 📊 Business Applications

- **E-commerce Optimization**: Target high-value customers
- **Marketing Campaigns**: Personalized advertising strategies
- **Customer Retention**: Identify at-risk customers
- **Inventory Management**: Predict demand patterns
- **User Experience**: Optimize website engagement

## 🔮 Future Enhancements

- Deep Learning models (Neural Networks)
- Real-time data streaming
- Advanced visualization dashboards
- API rate limiting and authentication
- Model versioning and A/B testing
- Cloud deployment (AWS/Azure)
- Database integration
- Automated model retraining

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
3. Add tests if applicable
4. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📞 Support

For questions or support:
- Email: info@purchasepredictor.com
- Phone: +1 (555) 123-4567
- GitHub Issues: [Create an issue](https://github.com/yourusername/product-purchase-predictor/issues)

## 🙏 Acknowledgments

- Scikit-learn team for excellent ML library
- Flask community for web framework
- Bootstrap team for responsive design components
- Chart.js for interactive visualizations

---
## Branch1 Update
Work in progress feature

## Branch2 Update
Completed documentation update


## Branch1 Update
Work in progress feature


**Made with ❤️ for Machine Learning enthusiasts and E-commerce professionals**
