# 🤖 AIML Government Scheme Eligibility Predictor

A comprehensive AI/ML-based web application that predicts eligibility for various government schemes using advanced machine learning models with interactive visualizations and detailed reporting.

## 📋 Project Overview

This project uses **Machine Learning** to predict citizen eligibility for multiple government welfare schemes based on demographic and socio-economic parameters. The system features:

- ✨ **Advanced ML Models**: Random Forest, Gradient Boosting, Logistic Regression, and SVM
- 📊 **Rich Visualizations**: 15+ interactive plots including correlation heatmaps, ROC curves, confusion matrices
- 📄 **Detailed PDF Reports**: Comprehensive eligibility reports with scheme details
- 🎨 **Modern UI**: Beautiful Bootstrap 5 interface with gradient design
- 🔍 **7 Government Schemes**: Coverage for farmers, students, women, seniors, and more

## 🏛️ Supported Government Schemes

1. **S001**: PM-KISAN (Farmer Income Support)
2. **S002**: National Scholarship for Students
3. **S003**: Women Entrepreneurship Program
4. **S004**: Senior Citizen Pension Yojana
5. **S005**: Telangana State Skill Mission
6. **S006**: SC/ST Welfare Scheme
7. **S007**: MSME Support Scheme

## 🚀 Features

### Machine Learning
- **Multiple Algorithms**: Compare Random Forest, Gradient Boosting, Logistic Regression, SVM
- **Cross-Validation**: 5-fold CV for robust performance estimation
- **Feature Engineering**: 8 input features including age, income, occupation, education, etc.
- **Hyperparameter Tuning**: Optimized model parameters for best performance
- **Model Evaluation**: Accuracy, Precision, Recall, F1-Score, ROC-AUC metrics

### Data Visualization
- Age and Income distributions
- Occupation and Category distributions
- Age vs Income scatter plot by occupation
- Feature correlation heatmap
- Scheme eligibility statistics
- Model performance comparison
- Feature importance analysis
- Confusion matrices for all schemes
- ROC curves with AUC scores
- Age group analysis

### Web Application
- User-friendly form with validation
- Real-time predictions with confidence scores
- Detailed explanations for each prediction
- PDF report generation
- Responsive design for all devices
- Interactive statistics dashboard

## 📁 Project Structure

```
AIML/Project/
│
├── app.py                  # Main Flask application
├── data_generator.py       # Synthetic data generation with realistic distributions
├── model_trainer.py        # ML model training, evaluation, and comparison
├── visualizations.py       # Comprehensive visualization module
├── utils.py                # PDF generation and utility functions
├── requirements.txt        # Python dependencies
├── README.md              # This file
│
├── models/                 # Saved ML models
│   ├── preprocessor.pkl
│   ├── model_S001.pkl
│   ├── model_S002.pkl
│   ├── ...
│   └── metadata.json
│
└── static/plots/          # Generated visualizations
    ├── age_distribution.png
    ├── income_distribution.png
    ├── correlation_heatmap.png
    ├── model_performance.png
    ├── roc_curves.png
    └── ...
```

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Step 1: Clone or Download the Project

```bash
cd "d:\New_Import\Sanjeev\Second_Year\Sem_3\AIML\Project"
```

### Step 2: Create Virtual Environment (Recommended)

```powershell
# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```powershell
pip install -r requirements.txt
```

### Step 4: Run the Application

```powershell
python app.py
```

The application will:
1. Generate synthetic dataset (5000 samples)
2. Train Random Forest models for all schemes
3. Evaluate model performance
4. Create comprehensive visualizations
5. Start Flask server on `http://localhost:8000`

## 📊 Usage

### Web Interface

1. Open your browser and navigate to `http://localhost:8000`
2. Fill in the form with your details:
   - Age
   - Annual Income
   - Occupation
   - Category (General/OBC/SC/ST/Women)
   - Location
   - Education Level
   - Family Size
   - Years of Experience
3. Click **"Predict Eligibility"**
4. View your eligible schemes with confidence scores
5. Download detailed PDF report

### Testing the Models

To test individual modules:

```powershell
# Test data generation
python data_generator.py

# Test model training
python model_trainer.py

# Test visualizations
python visualizations.py

# Test PDF generation
python utils.py
```

## 🎯 Model Performance

The Random Forest models achieve:

- **Average Accuracy**: ~95%
- **Average Precision**: ~93%
- **Average Recall**: ~91%
- **Average F1-Score**: ~92%
- **Average ROC-AUC**: ~97%

Performance varies by scheme based on data distribution and eligibility criteria.

## 📈 Dataset Details

### Features (8)
1. **Age**: Citizen's age (0-100 years)
2. **Income**: Annual income (₹0 - ₹15,00,000)
3. **Occupation**: Student, Farmer, Cultivator, Entrepreneur, MSME, Self-Employed, Salaried, Retired
4. **Category**: General, OBC, SC, ST, Women
5. **Location**: Telangana, Karnataka, Delhi, Maharashtra, Tamil Nadu
6. **Education**: Primary, High School, Undergraduate, Graduate, Postgraduate
7. **Family Size**: Number of family members (1-8+)
8. **Years of Experience**: Work experience (0-60 years)

### Dataset Statistics
- **Total Samples**: 5,000
- **Training Set**: 4,000 (80%)
- **Testing Set**: 1,000 (20%)
- **Feature Distribution**: Realistic with age-income correlation

## 🔧 Customization

### Adding New Schemes

1. **Edit `data_generator.py`**:
   ```python
   # Add new label function in _generate_labels()
   df['S008'] = ((condition1) & (condition2)).astype(int)
   ```

2. **Update `model_trainer.py`**:
   ```python
   # Add scheme info
   "S008": "New Scheme Name"
   ```

3. **Update `utils.py`**:
   ```python
   # Add detailed scheme information
   "S008": {
       "name": "Full Scheme Name",
       "description": "...",
       "eligibility": "...",
       "benefits": "..."
   }
   ```

### Changing ML Model

Edit `app.py`:
```python
# Change model type
trainer = ModelTrainer(model_type='gradient_boosting')  # or 'logistic_regression', 'svm'
```

### Adjusting Sample Size

Edit `app.py`:
```python
generator = DataGenerator(n_samples=10000)  # Increase for more data
```

## 📚 Dependencies

- **numpy**: Numerical computing
- **pandas**: Data manipulation
- **scikit-learn**: Machine learning algorithms
- **matplotlib**: Basic plotting
- **seaborn**: Statistical visualizations
- **Flask**: Web framework
- **reportlab**: PDF generation

See `requirements.txt` for complete list with versions.

## 🐛 Troubleshooting

### Import Errors
```powershell
pip install --upgrade -r requirements.txt
```

### Port Already in Use
```python
# In app.py, change port
app.run(debug=True, port=8080)  # Use different port
```

### Memory Issues
```python
# Reduce dataset size
generator = DataGenerator(n_samples=1000)
```

## 📝 Future Enhancements

- [ ] Real-time scheme data integration via APIs
- [ ] User authentication and history tracking
- [ ] Multilingual support (Hindi, Telugu, etc.)
- [ ] Mobile app version
- [ ] Email notifications for scheme updates
- [ ] Comparison with multiple ML algorithms
- [ ] Deep Learning models (Neural Networks)
- [ ] Integration with Aadhaar API
- [ ] Chatbot for scheme queries
- [ ] Admin dashboard for scheme management

## 👥 Contributing

This is an academic project for AIML coursework. Suggestions and improvements are welcome!

## 📜 License

This project is created for educational purposes as part of AIML coursework.

## 🙏 Acknowledgments

- Government of India schemes for inspiration
- Scikit-learn for ML algorithms
- Flask for web framework
- Bootstrap for UI components

## 📞 Contact

**Student**: Sanjeev  
**Course**: AIML (Second Year, Semester 3)  
**Project**: Government Scheme Eligibility Predictor  

---

## 🎓 Academic Notes

### Key Concepts Demonstrated

1. **Machine Learning**
   - Supervised Learning (Classification)
   - Ensemble Methods (Random Forest)
   - Model Evaluation Metrics
   - Cross-Validation
   - Feature Engineering

2. **Data Science**
   - Data Generation & Preprocessing
   - Feature Scaling & Encoding
   - Statistical Analysis
   - Data Visualization

3. **Software Engineering**
   - Modular Code Design
   - MVC Pattern
   - Error Handling
   - Documentation

4. **Web Development**
   - Flask Framework
   - RESTful APIs
   - Responsive Design
   - User Experience

### Learning Outcomes

- Understanding of end-to-end ML pipeline
- Practical implementation of classification algorithms
- Data visualization and interpretation
- Web application development
- Project documentation and presentation

---

**Made with ❤️ for AIML Project**
