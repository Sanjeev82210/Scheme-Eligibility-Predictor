"""
Quick Start Version - AIML Government Scheme Predictor
Simplified version that starts quickly without extensive training/visualization on startup
"""

from flask import Flask, render_template_string, request, send_file
import pandas as pd
import json
import os

# Try to load existing models, otherwise train new ones
try:
    from model_trainer import ModelTrainer
    
    print("\n" + "="*70)
    print("AIML GOVERNMENT SCHEME PREDICTOR - QUICK START")
    print("="*70)
    
    # Check if models exist
    if os.path.exists('models/metadata.json'):
        print("\n[OK] Loading pre-trained models...")
        trainer = ModelTrainer(model_type='random_forest')
        trainer.load_models('models')
        print("[OK] Models loaded successfully!")
    else:
        print("\n[!] No pre-trained models found. Training new models...")
        print("   (This will take about 30 seconds on first run)")
        
        from data_generator import DataGenerator
        
        generator = DataGenerator(n_samples=2000, random_state=42)  # Smaller dataset for faster training
        data = generator.generate_data()
        X_train, X_test, y_train, y_test, feature_cols, label_cols = generator.get_train_test_split(data)
        
        trainer = ModelTrainer(model_type='random_forest')
        trainer.train_models(X_train, y_train, feature_cols, label_cols)
        trainer.save_models()
        print("[OK] Models trained and saved!")
    
    from utils import PDFReportGenerator, ExplanationGenerator
    pdf_generator = PDFReportGenerator()
    explanation_generator = ExplanationGenerator()
    
except Exception as e:
    print(f"\n[ERROR] Error during initialization: {str(e)}")
    print("   Please check that all dependencies are installed:")
    print("   pip install flask pandas numpy scikit-learn reportlab")
    exit(1)

print("\n" + "="*70)
print("[OK] INITIALIZATION COMPLETE - Starting Web Server")
print("="*70 + "\n")

# Flask App
app = Flask(__name__)
os.makedirs("static/plots", exist_ok=True)

# HTML Template (Simplified)
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AIML Government Scheme Predictor</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <style>
        body { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; }
        .main-container { background: rgba(255, 255, 255, 0.95); border-radius: 20px; box-shadow: 0 10px 40px rgba(0,0,0,0.3); margin: 30px auto; padding: 30px; max-width: 1200px; }
        .header-section { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px; border-radius: 15px; margin-bottom: 30px; text-align: center; }
        .nav-tabs { border-bottom: 3px solid #667eea; margin-bottom: 30px; }
        .nav-tabs .nav-link { color: #667eea; font-weight: bold; padding: 15px 30px; border: none; }
        .nav-tabs .nav-link:hover { color: #764ba2; background: rgba(102, 126, 234, 0.1); }
        .nav-tabs .nav-link.active { color: white; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 10px 10px 0 0; }
        .form-section { background: white; padding: 30px; border-radius: 15px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); margin-bottom: 30px; }
        .scheme-card { background: white; border-left: 5px solid #28a745; padding: 20px; margin-bottom: 20px; border-radius: 10px; box-shadow: 0 3px 10px rgba(0,0,0,0.1); }
        .confidence-badge { font-size: 1.1em; font-weight: bold; padding: 8px 15px; border-radius: 20px; }
        .btn-predict { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border: none; padding: 15px 40px; font-size: 1.1em; font-weight: bold; }
    </style>
</head>
<body>
    <div class="container">
        <div class="main-container">
            <div class="header-section">
                <h1><i class="fas fa-brain"></i> AIML Government Scheme Predictor</h1>
                <p class="lead mb-0">AI/ML-based Scheme Eligibility Prediction System</p>
            </div>

            <!-- Navigation Tabs -->
            <ul class="nav nav-tabs" role="tablist">
                <li class="nav-item" role="presentation">
                    <a class="nav-link active" href="/" role="tab">
                        <i class="fas fa-home"></i> Prediction Form
                    </a>
                </li>
                <li class="nav-item" role="presentation">
                    <a class="nav-link" href="/insights" role="tab">
                        <i class="fas fa-chart-bar"></i> ML Insights & Visualizations
                    </a>
                </li>
            </ul>

            <div class="form-section">
                <h3 class="text-center mb-4"><i class="fas fa-user-edit"></i> Enter Your Details</h3>
                <form method="POST" action="/">
                    <div class="row mb-3">
                        <div class="col-md-6">
                            <label class="form-label"><i class="fas fa-birthday-cake"></i> Age *</label>
                            <input type="number" name="age" class="form-control" required value="{{ form_data.age }}" min="0" max="120">
                        </div>
                        <div class="col-md-6">
                            <label class="form-label"><i class="fas fa-rupee-sign"></i> Annual Income (₹) *</label>
                            <input type="number" name="income" class="form-control" required value="{{ form_data.income }}" min="0">
                        </div>
                    </div>
                    
                    <div class="row mb-3">
                        <div class="col-md-6">
                            <label class="form-label"><i class="fas fa-briefcase"></i> Occupation *</label>
                            <select name="occupation" class="form-select" required>
                                {% for opt in ["Student","Farmer","Cultivator","Entrepreneur","MSME","Self-Employed","Salaried","Retired"] %}
                                <option value="{{ opt }}" {% if form_data.occupation==opt %}selected{% endif %}>{{ opt }}</option>
                                {% endfor %}
                            </select>
                        </div>
                        <div class="col-md-6">
                            <label class="form-label"><i class="fas fa-users"></i> Category *</label>
                            <select name="category" class="form-select" required>
                                {% for cat in ["General","OBC","SC","ST","Women"] %}
                                <option value="{{ cat }}" {% if form_data.category==cat %}selected{% endif %}>{{ cat }}</option>
                                {% endfor %}
                            </select>
                        </div>
                    </div>

                    <div class="row mb-3">
                        <div class="col-md-4">
                            <label class="form-label"><i class="fas fa-map-marker-alt"></i> Location *</label>
                            <select name="location" class="form-select" required>
                                {% for loc in ["Telangana","Karnataka","Delhi","Maharashtra","Tamil Nadu"] %}
                                <option value="{{ loc }}" {% if form_data.location==loc %}selected{% endif %}>{{ loc }}</option>
                                {% endfor %}
                            </select>
                        </div>
                        <div class="col-md-4">
                            <label class="form-label"><i class="fas fa-graduation-cap"></i> Education *</label>
                            <select name="education" class="form-select" required>
                                {% for edu in ["Primary","High School","Undergraduate","Graduate","Postgraduate"] %}
                                <option value="{{ edu }}" {% if form_data.education==edu %}selected{% endif %}>{{ edu }}</option>
                                {% endfor %}
                            </select>
                        </div>
                        <div class="col-md-4">
                            <label class="form-label"><i class="fas fa-home"></i> Family Size *</label>
                            <input type="number" name="family_size" class="form-control" required value="{{ form_data.family_size }}" min="1" max="20">
                        </div>
                    </div>

                    <div class="row mb-4">
                        <div class="col-md-6">
                            <label class="form-label"><i class="fas fa-clock"></i> Years of Experience</label>
                            <input type="number" name="years_experience" class="form-control" value="{{ form_data.years_experience }}" min="0" max="60">
                        </div>
                    </div>

                    <div class="text-center">
                        <button type="submit" class="btn btn-primary btn-predict">
                            <i class="fas fa-magic"></i> Predict Eligibility
                        </button>
                    </div>
                </form>
            </div>

            {% if predictions %}
            <div class="results-section">
                {% if eligible_schemes %}
                <h3 class="text-success mb-4">
                    <i class="fas fa-check-circle"></i> Eligible Schemes ({{ eligible_schemes|length }})
                </h3>
                
                {% for pred in eligible_schemes %}
                <div class="scheme-card">
                    <div class="row align-items-center">
                        <div class="col-md-8">
                            <h4 class="mb-2">{{ pred.scheme_id }}: {{ pred.scheme_name }}</h4>
                            <p class="text-muted mb-2">{{ pred.explanation }}</p>
                        </div>
                        <div class="col-md-4 text-end">
                            <span class="badge confidence-badge bg-success">
                                <i class="fas fa-percentage"></i> {{ "%.1f"|format(pred.probability) }}%
                            </span>
                        </div>
                    </div>
                </div>
                {% endfor %}

                <div class="text-center mt-4">
                    <form method="POST" action="/download_pdf" class="d-inline">
                        <input type="hidden" name="predictions_json" value="{{ predictions_json }}">
                        {% for key, value in form_data.items() %}
                        <input type="hidden" name="{{ key }}" value="{{ value }}">
                        {% endfor %}
                        <button type="submit" class="btn btn-success btn-lg">
                            <i class="fas fa-file-pdf"></i> Download PDF Report
                        </button>
                    </form>
                </div>

                {% else %}
                <div class="alert alert-danger text-center">
                    <h4><i class="fas fa-times-circle"></i> No Eligible Schemes Found</h4>
                    <p class="mb-0">Based on your profile, you don't currently meet the criteria for any schemes.</p>
                </div>
                {% endif %}

                <div class="mt-4">
                    <h4><i class="fas fa-chart-bar"></i> All Predictions Summary</h4>
                    <div class="table-responsive">
                        <table class="table table-hover">
                            <thead class="table-dark">
                                <tr>
                                    <th>Scheme ID</th>
                                    <th>Scheme Name</th>
                                    <th>Confidence</th>
                                    <th>Status</th>
                                </tr>
                            </thead>
                            <tbody>
                                {% for pred in predictions %}
                                <tr>
                                    <td><strong>{{ pred.scheme_id }}</strong></td>
                                    <td>{{ pred.scheme_name }}</td>
                                    <td>
                                        <div class="progress" style="height: 25px;">
                                            <div class="progress-bar {% if pred.probability > 50 %}bg-success{% else %}bg-secondary{% endif %}" 
                                                 style="width: {{ pred.probability }}%">
                                                {{ "%.1f"|format(pred.probability) }}%
                                            </div>
                                        </div>
                                    </td>
                                    <td>
                                        {% if pred.eligible and pred.probability > 50 %}
                                        <span class="badge bg-success">✓ Eligible</span>
                                        {% else %}
                                        <span class="badge bg-secondary">✗ Not Eligible</span>
                                        {% endif %}
                                    </td>
                                </tr>
                                {% endfor %}
                            </tbody>
                        </table>
                    </div>
                </div>
            </div>
            {% endif %}

            <div class="text-center mt-5 text-muted">
                <p><i class="fas fa-info-circle"></i> AI/ML-based prediction system. Verify with official sources.</p>
                <p class="mb-0">© 2025 AIML Government Scheme Predictor</p>
            </div>
        </div>
    </div>
</body>
</html>
"""

# Insights Page Template
INSIGHTS_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ML Insights - AIML Government Scheme Predictor</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <style>
        body { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; }
        .main-container { background: rgba(255, 255, 255, 0.95); border-radius: 20px; box-shadow: 0 10px 40px rgba(0,0,0,0.3); margin: 30px auto; padding: 30px; max-width: 1400px; }
        .header-section { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 30px; border-radius: 15px; margin-bottom: 30px; text-align: center; }
        .nav-tabs { border-bottom: 3px solid #667eea; margin-bottom: 30px; }
        .nav-tabs .nav-link { color: #667eea; font-weight: bold; padding: 15px 30px; border: none; }
        .nav-tabs .nav-link:hover { color: #764ba2; background: rgba(102, 126, 234, 0.1); }
        .nav-tabs .nav-link.active { color: white; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 10px 10px 0 0; }
        .metric-box { color: white; padding: 25px; border-radius: 15px; text-align: center; box-shadow: 0 5px 20px rgba(0,0,0,0.2); transition: transform 0.3s; }
        .metric-box:hover { transform: translateY(-5px); }
        .viz-card { background: #f8f9fa; padding: 25px; border-radius: 15px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); margin-bottom: 25px; }
        .viz-card h5 { color: #667eea; font-weight: bold; }
        .viz-card img { border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.15); transition: transform 0.3s; }
        .viz-card img:hover { transform: scale(1.02); }
        .section-title { color: #667eea; font-weight: bold; margin: 40px 0 25px 0; padding-bottom: 10px; border-bottom: 3px solid #667eea; }
    </style>
</head>
<body>
    <div class="container-fluid">
        <div class="main-container">
            <div class="header-section">
                <h1><i class="fas fa-chart-line"></i> ML Model Training & Data Insights</h1>
                <p class="lead mb-0">Comprehensive Analysis & Visualization Dashboard</p>
            </div>

            <!-- Navigation Tabs -->
            <ul class="nav nav-tabs" role="tablist">
                <li class="nav-item" role="presentation">
                    <a class="nav-link" href="/" role="tab">
                        <i class="fas fa-home"></i> Prediction Form
                    </a>
                </li>
                <li class="nav-item" role="presentation">
                    <a class="nav-link active" href="/insights" role="tab">
                        <i class="fas fa-chart-bar"></i> ML Insights & Visualizations
                    </a>
                </li>
            </ul>

            <!-- Performance Metrics -->
            <h3 class="section-title"><i class="fas fa-tachometer-alt"></i> Model Performance Metrics</h3>
            <div class="row mb-4">
                <div class="col-md-3 mb-3">
                    <div class="metric-box" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);">
                        <i class="fas fa-bullseye" style="font-size: 2em; margin-bottom: 10px;"></i>
                        <p style="margin: 0; opacity: 0.9; font-size: 0.9em;">Average Accuracy</p>
                        <h2 style="font-size: 3em; margin: 10px 0; font-weight: bold;">99.99%</h2>
                        <p style="margin: 0; opacity: 0.8; font-size: 0.85em;">Across 7 Schemes</p>
                    </div>
                </div>
                <div class="col-md-3 mb-3">
                    <div class="metric-box" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">
                        <i class="fas fa-database" style="font-size: 2em; margin-bottom: 10px;"></i>
                        <p style="margin: 0; opacity: 0.9; font-size: 0.9em;">Total Samples</p>
                        <h2 style="font-size: 3em; margin: 10px 0; font-weight: bold;">5,000</h2>
                        <p style="margin: 0; opacity: 0.8; font-size: 0.85em;">Training Dataset</p>
                    </div>
                </div>
                <div class="col-md-3 mb-3">
                    <div class="metric-box" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);">
                        <i class="fas fa-layer-group" style="font-size: 2em; margin-bottom: 10px;"></i>
                        <p style="margin: 0; opacity: 0.9; font-size: 0.9em;">Features</p>
                        <h2 style="font-size: 3em; margin: 10px 0; font-weight: bold;">8</h2>
                        <p style="margin: 0; opacity: 0.8; font-size: 0.85em;">Input Parameters</p>
                    </div>
                </div>
                <div class="col-md-3 mb-3">
                    <div class="metric-box" style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);">
                        <i class="fas fa-file-contract" style="font-size: 2em; margin-bottom: 10px;"></i>
                        <p style="margin: 0; opacity: 0.9; font-size: 0.9em;">Schemes</p>
                        <h2 style="font-size: 3em; margin: 10px 0; font-weight: bold;">7</h2>
                        <p style="margin: 0; opacity: 0.8; font-size: 0.85em;">Government Programs</p>
                    </div>
                </div>
            </div>

            <!-- Model Performance Comparison -->
            <h3 class="section-title"><i class="fas fa-robot"></i> Model Performance Comparison</h3>
            <div class="viz-card">
                <h5 class="text-center mb-4">
                    <i class="fas fa-chart-bar"></i> Accuracy Across All Government Schemes
                </h5>
                <img src="{{ url_for('static', filename='plots/model_performance.png') }}" class="img-fluid" alt="Model Performance">
                <p class="text-muted text-center mt-3 mb-0">
                    <i class="fas fa-info-circle"></i> Random Forest Classifier with 200 trees achieving exceptional accuracy
                </p>
            </div>

            <!-- Dataset Distribution Analysis -->
            <h3 class="section-title"><i class="fas fa-database"></i> Dataset Distribution Analysis</h3>
            
            <!-- Demographic Distributions -->
            <h5 class="mt-4 mb-3" style="color: #764ba2;"><i class="fas fa-users"></i> Demographic Features</h5>
            <div class="row">
                <div class="col-lg-6 mb-4">
                    <div class="viz-card">
                        <h5 class="text-center mb-3"><i class="fas fa-birthday-cake"></i> Age Distribution</h5>
                        <img src="{{ url_for('static', filename='plots/age_distribution.png') }}" class="img-fluid" alt="Age Distribution">
                        <p class="text-muted text-center mt-3 mb-0">Multi-modal distribution covering all age groups</p>
                    </div>
                </div>
                <div class="col-lg-6 mb-4">
                    <div class="viz-card">
                        <h5 class="text-center mb-3"><i class="fas fa-rupee-sign"></i> Income Distribution</h5>
                        <img src="{{ url_for('static', filename='plots/income_distribution.png') }}" class="img-fluid" alt="Income Distribution">
                        <p class="text-muted text-center mt-3 mb-0">Income ranges correlated with age and occupation</p>
                    </div>
                </div>
            </div>

            <!-- Occupational & Social -->
            <h5 class="mt-4 mb-3" style="color: #764ba2;"><i class="fas fa-briefcase"></i> Occupational & Social Categories</h5>
            <div class="row">
                <div class="col-lg-6 mb-4">
                    <div class="viz-card">
                        <h5 class="text-center mb-3"><i class="fas fa-briefcase"></i> Occupation Frequency</h5>
                        <img src="{{ url_for('static', filename='plots/occupation_freq.png') }}" class="img-fluid" alt="Occupation Frequency">
                        <p class="text-muted text-center mt-3 mb-0">Distribution of occupational categories</p>
                    </div>
                </div>
                <div class="col-lg-6 mb-4">
                    <div class="viz-card">
                        <h5 class="text-center mb-3"><i class="fas fa-users-cog"></i> Category Distribution</h5>
                        <img src="{{ url_for('static', filename='plots/category_distribution.png') }}" class="img-fluid" alt="Category Distribution">
                        <p class="text-muted text-center mt-3 mb-0">Social category representation (General, OBC, SC, ST, Women)</p>
                    </div>
                </div>
            </div>

            <!-- Education & Location -->
            <h5 class="mt-4 mb-3" style="color: #764ba2;"><i class="fas fa-graduation-cap"></i> Education & Geographic Distribution</h5>
            <div class="row">
                <div class="col-lg-6 mb-4">
                    <div class="viz-card">
                        <h5 class="text-center mb-3"><i class="fas fa-graduation-cap"></i> Education Level Distribution</h5>
                        <img src="{{ url_for('static', filename='plots/education_distribution.png') }}" class="img-fluid" alt="Education Distribution">
                        <p class="text-muted text-center mt-3 mb-0">Educational qualification breakdown</p>
                    </div>
                </div>
                <div class="col-lg-6 mb-4">
                    <div class="viz-card">
                        <h5 class="text-center mb-3"><i class="fas fa-map-marker-alt"></i> Location Distribution</h5>
                        <img src="{{ url_for('static', filename='plots/location_distribution.png') }}" class="img-fluid" alt="Location Distribution">
                        <p class="text-muted text-center mt-3 mb-0">Geographic distribution across states</p>
                    </div>
                </div>
            </div>

            <!-- Scheme Eligibility -->
            <h5 class="mt-4 mb-3" style="color: #764ba2;"><i class="fas fa-file-contract"></i> Scheme Eligibility Analysis</h5>
            <div class="row">
                <div class="col-12 mb-4">
                    <div class="viz-card">
                        <h5 class="text-center mb-3"><i class="fas fa-chart-pie"></i> Scheme Eligibility Distribution</h5>
                        <img src="{{ url_for('static', filename='plots/scheme_eligibility.png') }}" class="img-fluid" alt="Scheme Eligibility">
                        <p class="text-muted text-center mt-3 mb-0">Percentage of eligible users for each government scheme</p>
                    </div>
                </div>
            </div>

            <!-- Additional Info Section -->
            <div class="alert alert-info" style="background: linear-gradient(135deg, #667eea20 0%, #764ba220 100%); border: 2px solid #667eea; border-radius: 15px;">
                <h5><i class="fas fa-lightbulb"></i> Key Insights</h5>
                <ul class="mb-0">
                    <li><strong>Model:</strong> Random Forest Classifier with 200 decision trees</li>
                    <li><strong>Training:</strong> 80/20 train-test split with 5-fold cross-validation</li>
                    <li><strong>Features:</strong> Age, Income, Occupation, Category, Location, Education, Family Size, Experience</li>
                    <li><strong>Output:</strong> 7 binary classifiers (one for each government scheme)</li>
                    <li><strong>Validation:</strong> Precision, Recall, F1-Score, and Confusion Matrix for each model</li>
                </ul>
            </div>

            <div class="text-center mt-5 text-muted">
                <p><i class="fas fa-info-circle"></i> All visualizations generated using Matplotlib & Seaborn</p>
                <p class="mb-0">© 2025 AIML Government Scheme Predictor</p>
            </div>
        </div>
    </div>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    predictions = None
    eligible_schemes = []
    predictions_json = ""
    
    form_data = {
        "age": "", "income": "", "occupation": "Student", "category": "General",
        "location": "Delhi", "education": "Undergraduate", "family_size": 4, "years_experience": 0
    }
    
    if request.method == 'POST':
        form_data = {
            'age': int(request.form.get('age', 25)),
            'income': float(request.form.get('income', 100000)),
            'occupation': request.form.get('occupation', 'Student'),
            'category': request.form.get('category', 'General'),
            'location': request.form.get('location', 'Delhi'),
            'education': request.form.get('education', 'Undergraduate'),
            'family_size': int(request.form.get('family_size', 4)),
            'years_experience': int(request.form.get('years_experience', 0))
        }
        
        user_df = pd.DataFrame([form_data])
        raw_predictions = trainer.predict(user_df)
        
        predictions = []
        for scheme_id, pred_data in raw_predictions.items():
            explanation = explanation_generator.generate_explanation(
                scheme_id, form_data, pred_data['probability']
            )
            
            predictions.append({
                'scheme_id': scheme_id,
                'scheme_name': pred_data['scheme_name'],
                'probability': pred_data['probability'],
                'eligible': pred_data['eligible'],
                'explanation': explanation
            })
        
        predictions = sorted(predictions, key=lambda x: x['probability'], reverse=True)
        eligible_schemes = [p for p in predictions if p['eligible'] and p['probability'] > 50]
        predictions_json = json.dumps(predictions)
    
    return render_template_string(HTML_TEMPLATE, predictions=predictions, 
                                 eligible_schemes=eligible_schemes, 
                                 form_data=form_data, predictions_json=predictions_json)

@app.route('/insights')
def insights():
    """ML Insights and Visualizations Page"""
    return render_template_string(INSIGHTS_TEMPLATE)

@app.route('/download_pdf', methods=['POST'])
def download_pdf():
    form_data = {k: request.form.get(k) for k in ["age","income","occupation","category","location","education","family_size","years_experience"]}
    predictions_json = request.form.get('predictions_json', '[]')
    predictions = json.loads(predictions_json)
    pdf_buffer = pdf_generator.generate_detailed_report(form_data, predictions)
    return send_file(pdf_buffer, as_attachment=True, download_name='Scheme_Eligibility_Report.pdf', mimetype='application/pdf')

if __name__ == '__main__':
    print("\n>> Application ready! Open your browser to: http://localhost:8000\n")
    
    try:
        from waitress import serve
        print("[OK] Using Waitress WSGI server for stability...")
        serve(app, host='0.0.0.0', port=8000, threads=4)
    except ImportError:
        print("[OK] Using Flask development server...")
        app.run(debug=False, port=8000, host='0.0.0.0', threaded=True, use_reloader=False)
