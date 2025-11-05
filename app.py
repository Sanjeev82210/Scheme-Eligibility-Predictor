"""
Enhanced AIML Government Scheme Eligibility Predictor
A comprehensive Flask application with advanced ML models and visualizations
"""

from flask import Flask, render_template_string, request, send_file, url_for
import pandas as pd
import json
import base64
import os
import warnings
warnings.filterwarnings('ignore')

# Import custom modules
from data_generator import DataGenerator
from model_trainer import ModelTrainer
from visualizations import Visualizer
from utils import PDFReportGenerator, ExplanationGenerator, validate_user_input

print("="*70)
print("INITIALIZING AIML GOVERNMENT SCHEME PREDICTOR")
print("="*70)

# === STEP 1: Generate Enhanced Dataset ===
print("\n[1/4] Generating synthetic dataset...")
generator = DataGenerator(n_samples=5000, random_state=42)
data = generator.generate_data()
X_train, X_test, y_train, y_test, feature_cols, label_cols = generator.get_train_test_split(data)
print(f"✓ Dataset generated: {len(data)} samples")
print(f"  Training set: {len(X_train)} samples")
print(f"  Testing set: {len(X_test)} samples")

# === STEP 2: Train ML Models ===
print("\n[2/4] Training Random Forest models...")
trainer = ModelTrainer(model_type='random_forest')
trainer.train_models(X_train, y_train, feature_cols, label_cols)
print("✓ Models trained successfully")

# === STEP 3: Evaluate Models ===
print("\n[3/4] Evaluating model performance...")
evaluation_results = trainer.evaluate_models(X_test, y_test)
feature_importance = trainer.get_feature_importance(top_n=10)

# Save models
print("\nSaving trained models...")
trainer.save_models()
print("✓ Models saved to 'models/' directory")

# === STEP 4: Create Visualizations ===
print("\n[4/4] Creating data visualizations...")
try:
    visualizer = Visualizer(output_dir='static/plots')
    visualizer.create_all_visualizations(
        data, 
        evaluation_results=evaluation_results,
        feature_importance=feature_importance,
        X_test=X_test,
        y_test=y_test,
        models=trainer.models,
        preprocessor=trainer.preprocessor
    )
except Exception as e:
    print(f"⚠️  Warning: Visualization generation encountered an issue: {str(e)}")
    print("   The application will still work, but some plots may be missing.")
    # Create empty plot directory
    os.makedirs('static/plots', exist_ok=True)

print("\n" + "="*70)
print("INITIALIZATION COMPLETE - Starting Flask Server")
print("="*70 + "\n")

# === Flask App Setup ===
app = Flask(__name__)
os.makedirs("static/plots", exist_ok=True)

# Initialize utility classes
pdf_generator = PDFReportGenerator()
explanation_generator = ExplanationGenerator()

# === HTML Template ===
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
        body {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }
        .main-container {
            background: rgba(255, 255, 255, 0.95);
            border-radius: 20px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.3);
            margin-top: 30px;
            margin-bottom: 30px;
            padding: 30px;
        }
        .header-section {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            border-radius: 15px;
            margin-bottom: 30px;
            text-align: center;
        }
        .form-section {
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            margin-bottom: 30px;
        }
        .results-section {
            margin-top: 30px;
        }
        .scheme-card {
            background: white;
            border-left: 5px solid #28a745;
            padding: 20px;
            margin-bottom: 20px;
            border-radius: 10px;
            box-shadow: 0 3px 10px rgba(0,0,0,0.1);
            transition: transform 0.3s;
        }
        .scheme-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 5px 20px rgba(0,0,0,0.15);
        }
        .confidence-badge {
            font-size: 1.1em;
            font-weight: bold;
            padding: 8px 15px;
            border-radius: 20px;
        }
        .stats-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 10px;
            text-align: center;
            margin-bottom: 20px;
        }
        .viz-section {
            background: white;
            padding: 30px;
            border-radius: 15px;
            margin-top: 40px;
        }
        .viz-card {
            margin-bottom: 30px;
            text-align: center;
        }
        .viz-card img {
            max-width: 100%;
            border-radius: 10px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            transition: transform 0.3s;
        }
        .viz-card img:hover {
            transform: scale(1.02);
        }
        .btn-predict {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border: none;
            padding: 15px 40px;
            font-size: 1.1em;
            font-weight: bold;
            transition: all 0.3s;
        }
        .btn-predict:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 20px rgba(102, 126, 234, 0.4);
        }
        .model-stats {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 10px;
            margin-top: 30px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="main-container">
            <!-- Header -->
            <div class="header-section">
                <h1><i class="fas fa-brain"></i> AIML Government Scheme Predictor</h1>
                <p class="lead mb-0">Advanced Machine Learning for Scheme Eligibility Prediction</p>
            </div>

            <!-- Statistics Cards -->
            <div class="row">
                <div class="col-md-3">
                    <div class="stats-card">
                        <h3>{{ total_schemes }}</h3>
                        <p class="mb-0">Total Schemes</p>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="stats-card">
                        <h3>{{ total_samples }}</h3>
                        <p class="mb-0">Training Samples</p>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="stats-card">
                        <h3>{{ avg_accuracy }}%</h3>
                        <p class="mb-0">Avg Accuracy</p>
                    </div>
                </div>
                <div class="col-md-3">
                    <div class="stats-card">
                        <h3>RF</h3>
                        <p class="mb-0">Model Type</p>
                    </div>
                </div>
            </div>

            <!-- Input Form -->
            <div class="form-section">
                <h3 class="text-center mb-4"><i class="fas fa-user-edit"></i> Enter Your Details</h3>
                <form method="POST" action="/">
                    <div class="row mb-3">
                        <div class="col-md-6">
                            <label class="form-label"><i class="fas fa-birthday-cake"></i> Age *</label>
                            <input type="number" name="age" class="form-control" required 
                                   value="{{ form_data.age }}" min="0" max="120">
                        </div>
                        <div class="col-md-6">
                            <label class="form-label"><i class="fas fa-rupee-sign"></i> Annual Income (₹) *</label>
                            <input type="number" name="income" class="form-control" required 
                                   value="{{ form_data.income }}" min="0">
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
                            <input type="number" name="family_size" class="form-control" required 
                                   value="{{ form_data.family_size }}" min="1" max="20">
                        </div>
                    </div>

                    <div class="row mb-4">
                        <div class="col-md-6">
                            <label class="form-label"><i class="fas fa-clock"></i> Years of Experience</label>
                            <input type="number" name="years_experience" class="form-control" 
                                   value="{{ form_data.years_experience }}" min="0" max="60">
                        </div>
                    </div>

                    <div class="text-center">
                        <button type="submit" class="btn btn-primary btn-predict">
                            <i class="fas fa-magic"></i> Predict Eligibility
                        </button>
                    </div>
                </form>
            </div>

            <!-- Results Section -->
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
                            <i class="fas fa-file-pdf"></i> Download Detailed PDF Report
                        </button>
                    </form>
                </div>

                {% else %}
                <div class="alert alert-danger text-center">
                    <h4><i class="fas fa-times-circle"></i> No Eligible Schemes Found</h4>
                    <p class="mb-0">Unfortunately, you don't currently meet the eligibility criteria for any schemes. 
                    Please verify your information or check scheme requirements.</p>
                </div>
                {% endif %}

                <!-- All Predictions Summary -->
                <div class="model-stats">
                    <h4 class="mb-3"><i class="fas fa-chart-bar"></i> All Predictions Summary</h4>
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

            <!-- Visualizations Section -->
            <div class="viz-section">
                <h3 class="text-center mb-4"><i class="fas fa-chart-line"></i> Data Insights & Model Performance</h3>
                
                <div class="row">
                    <div class="col-md-6 viz-card">
                        <h5>Age Distribution</h5>
                        <img src="{{ url_for('static', filename='plots/age_distribution.png') }}" alt="Age Distribution">
                    </div>
                    <div class="col-md-6 viz-card">
                        <h5>Income Distribution</h5>
                        <img src="{{ url_for('static', filename='plots/income_distribution.png') }}" alt="Income Distribution">
                    </div>
                    <div class="col-md-6 viz-card">
                        <h5>Occupation Distribution</h5>
                        <img src="{{ url_for('static', filename='plots/occupation_distribution.png') }}" alt="Occupation">
                    </div>
                    <div class="col-md-6 viz-card">
                        <h5>Category Distribution</h5>
                        <img src="{{ url_for('static', filename='plots/category_distribution.png') }}" alt="Category">
                    </div>
                    <div class="col-md-6 viz-card">
                        <h5>Age vs Income Analysis</h5>
                        <img src="{{ url_for('static', filename='plots/age_income_scatter.png') }}" alt="Age vs Income">
                    </div>
                    <div class="col-md-6 viz-card">
                        <h5>Scheme Eligibility Stats</h5>
                        <img src="{{ url_for('static', filename='plots/scheme_eligibility.png') }}" alt="Eligibility">
                    </div>
                    <div class="col-12 viz-card">
                        <h5>Feature Correlation Heatmap</h5>
                        <img src="{{ url_for('static', filename='plots/correlation_heatmap.png') }}" alt="Correlation">
                    </div>
                    <div class="col-12 viz-card">
                        <h5>Model Performance Comparison</h5>
                        <img src="{{ url_for('static', filename='plots/model_performance.png') }}" alt="Performance">
                    </div>
                    <div class="col-12 viz-card">
                        <h5>Feature Importance Analysis</h5>
                        <img src="{{ url_for('static', filename='plots/feature_importance.png') }}" alt="Feature Importance">
                    </div>
                    <div class="col-12 viz-card">
                        <h5>Confusion Matrices</h5>
                        <img src="{{ url_for('static', filename='plots/confusion_matrices.png') }}" alt="Confusion Matrices">
                    </div>
                    <div class="col-12 viz-card">
                        <h5>ROC Curves</h5>
                        <img src="{{ url_for('static', filename='plots/roc_curves.png') }}" alt="ROC Curves">
                    </div>
                </div>
            </div>

            <!-- Footer -->
            <div class="text-center mt-5 text-muted">
                <p><i class="fas fa-info-circle"></i> This is an AI/ML-based prediction system. 
                Please verify eligibility with official government sources.</p>
                <p class="mb-0">© 2025 AIML Government Scheme Predictor | Powered by Random Forest ML</p>
            </div>
        </div>
    </div>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
"""

# === Flask Routes ===
@app.route('/', methods=['GET', 'POST'])
def index():
    """Main page with form and predictions"""
    predictions = None
    eligible_schemes = []
    predictions_json = ""
    
    # Default form data
    form_data = {
        "age": "",
        "income": "",
        "occupation": "Student",
        "category": "General",
        "location": "Delhi",
        "education": "Undergraduate",
        "family_size": 4,
        "years_experience": 0
    }
    
    if request.method == 'POST':
        # Get form data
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
        
        # Validate input
        errors = validate_user_input(form_data)
        if errors:
            # Handle validation errors (in production, you'd show these to user)
            print("Validation errors:", errors)
        
        # Create DataFrame for prediction
        user_df = pd.DataFrame([form_data])
        
        # Make predictions
        raw_predictions = trainer.predict(user_df)
        
        # Format predictions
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
        
        # Sort by probability
        predictions = sorted(predictions, key=lambda x: x['probability'], reverse=True)
        
        # Get eligible schemes (>50% confidence)
        eligible_schemes = [p for p in predictions if p['eligible'] and p['probability'] > 50]
        
        # Convert to JSON for PDF generation
        predictions_json = json.dumps(predictions)
    
    # Calculate statistics
    total_schemes = len(trainer.label_cols)
    total_samples = len(data)
    avg_accuracy = sum(r['accuracy'] for r in evaluation_results.values()) / len(evaluation_results) * 100
    
    return render_template_string(
        HTML_TEMPLATE,
        predictions=predictions,
        eligible_schemes=eligible_schemes,
        form_data=form_data,
        predictions_json=predictions_json,
        total_schemes=total_schemes,
        total_samples=total_samples,
        avg_accuracy=f"{avg_accuracy:.1f}"
    )


@app.route('/download_pdf', methods=['POST'])
def download_pdf():
    """Generate and download PDF report"""
    # Get form data
    form_data = {
        'age': request.form.get('age'),
        'income': request.form.get('income'),
        'occupation': request.form.get('occupation'),
        'category': request.form.get('category'),
        'location': request.form.get('location'),
        'education': request.form.get('education'),
        'family_size': request.form.get('family_size'),
        'years_experience': request.form.get('years_experience')
    }
    
    # Get predictions
    predictions_json = request.form.get('predictions_json', '[]')
    predictions = json.loads(predictions_json)
    
    # Generate PDF
    pdf_buffer = pdf_generator.generate_detailed_report(form_data, predictions)
    
    return send_file(
        pdf_buffer,
        as_attachment=True,
        download_name='Government_Scheme_Eligibility_Report.pdf',
        mimetype='application/pdf'
    )


if __name__ == '__main__':
    app.run(debug=True, port=8000, host='0.0.0.0')
