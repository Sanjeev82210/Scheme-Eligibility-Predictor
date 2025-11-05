"""
Enhanced AIML Government Scheme Predictor
With comprehensive ML training visualization and model performance metrics
"""

from flask import Flask, render_template_string, request, send_file, url_for
import pandas as pd
import numpy as np
import json
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

# Initialize components
from data_generator import DataGenerator
from model_trainer import ModelTrainer
from utils import PDFReportGenerator, ExplanationGenerator

print("\n" + "="*80)
print("  AIML GOVERNMENT SCHEME PREDICTOR - ENHANCED VERSION WITH ML INSIGHTS")
print("="*80)

# Generate and train models
print("\n📊 STEP 1: Generating Synthetic Dataset...")
generator = DataGenerator(n_samples=5000, random_state=42)
data = generator.generate_data()
X_train, X_test, y_train, y_test, feature_cols, label_cols = generator.get_train_test_split(data)
print(f"✓ Dataset created: {len(data)} samples")
print(f"✓ Training set: {len(X_train)} samples | Test set: {len(X_test)} samples")
print(f"✓ Features: {len(feature_cols)} | Target schemes: {len(label_cols)}")

print("\n🤖 STEP 2: Training Machine Learning Models...")
print("   (Training without cross-validation for faster startup)")
trainer = ModelTrainer(model_type='random_forest')

# Quick training without cross-validation
trainer.feature_cols = feature_cols
trainer.label_cols = label_cols
trainer.create_preprocessor(X_train)
X_train_processed = trainer.preprocessor.transform(X_train)

for scheme in label_cols:
    print(f"  Training {scheme}...", end=" ")
    model = trainer.get_model()
    model.fit(X_train_processed, y_train[scheme])
    trainer.models[scheme] = model
    train_acc = (model.predict(X_train_processed) == y_train[scheme]).mean()
    print(f"✓ (Accuracy: {train_acc:.4f})")

print("✓ All models trained successfully!")

print("\n📈 STEP 3: Evaluating Model Performance...")
evaluation_results = trainer.evaluate_models(X_test, y_test)

# Calculate overall metrics
overall_metrics = {
    'accuracy': [], 'precision': [], 'recall': [], 'f1': []
}
print("\n" + "-"*80)
print("MODEL PERFORMANCE SUMMARY:")
print("-"*80)
for scheme_id, metrics in evaluation_results.items():
    print(f"\n{scheme_id}:")
    print(f"  Accuracy:  {metrics['accuracy']:.4f}")
    print(f"  Precision: {metrics['precision']:.4f}")
    print(f"  Recall:    {metrics['recall']:.4f}")
    print(f"  F1-Score:  {metrics['f1_score']:.4f}")
    
    overall_metrics['accuracy'].append(metrics['accuracy'])
    overall_metrics['precision'].append(metrics['precision'])
    overall_metrics['recall'].append(metrics['recall'])
    overall_metrics['f1'].append(metrics['f1_score'])

avg_accuracy = np.mean(overall_metrics['accuracy'])
avg_precision = np.mean(overall_metrics['precision'])
avg_recall = np.mean(overall_metrics['recall'])
avg_f1 = np.mean(overall_metrics['f1'])

print("\n" + "-"*80)
print("AVERAGE PERFORMANCE ACROSS ALL SCHEMES:")
print("-"*80)
print(f"  Average Accuracy:  {avg_accuracy:.4f}")
print(f"  Average Precision: {avg_precision:.4f}")
print(f"  Average Recall:    {avg_recall:.4f}")
print(f"  Average F1-Score:  {avg_f1:.4f}")
print("-"*80)

# Save models
print("\n💾 STEP 4: Saving trained models...")
trainer.save_models()
print("✓ Models saved successfully!")

# Generate visualizations
print("\n🎨 STEP 5: Creating visualization plots...")
os.makedirs("static/plots", exist_ok=True)

# 1. Age distribution
plt.figure(figsize=(8, 5))
sns.histplot(data['age'], bins=30, kde=True, color='skyblue')
plt.title('Age Distribution of Citizens', fontsize=14, fontweight='bold')
plt.xlabel('Age (years)')
plt.ylabel('Frequency')
plt.tight_layout()
plt.savefig('static/plots/age_distribution.png', dpi=100, bbox_inches='tight')
plt.close()
print("  ✓ Age distribution plot")

# 2. Income distribution
plt.figure(figsize=(8, 5))
sns.histplot(data['income'], bins=40, kde=True, color='orange')
plt.title('Income Distribution', fontsize=14, fontweight='bold')
plt.xlabel('Annual Income (₹)')
plt.ylabel('Frequency')
plt.tight_layout()
plt.savefig('static/plots/income_distribution.png', dpi=100, bbox_inches='tight')
plt.close()
print("  ✓ Income distribution plot")

# 3. Occupation frequency
plt.figure(figsize=(10, 6))
occupation_counts = data['occupation'].value_counts()
sns.barplot(x=occupation_counts.values, y=occupation_counts.index, palette='viridis')
plt.title('Occupation Distribution', fontsize=14, fontweight='bold')
plt.xlabel('Count')
plt.ylabel('Occupation')
for i, v in enumerate(occupation_counts.values):
    plt.text(v + 20, i, str(v), va='center')
plt.tight_layout()
plt.savefig('static/plots/occupation_freq.png', dpi=100, bbox_inches='tight')
plt.close()
print("  ✓ Occupation frequency plot")

# 4. Scheme eligibility counts
try:
    plt.figure(figsize=(10, 6))
    scheme_counts = data[label_cols].sum().sort_values(ascending=True)
    plt.barh(range(len(scheme_counts)), scheme_counts.values, color='steelblue')
    plt.yticks(range(len(scheme_counts)), scheme_counts.index)
    plt.xlabel('Number of Eligible Users')
    plt.ylabel('Scheme ID')
    plt.title('Scheme Eligibility Distribution', fontsize=14, fontweight='bold')
    for i, v in enumerate(scheme_counts.values):
        plt.text(v + 30, i, f'{v}', va='center')
    plt.tight_layout()
    plt.savefig('static/plots/scheme_eligibility.png', dpi=100, bbox_inches='tight')
    plt.close()
    print("  ✓ Scheme eligibility plot")
except Exception as e:
    print(f"  ⚠ Warning: Could not create scheme eligibility plot: {e}")
    plt.close('all')

# 5. Model performance comparison
try:
    plt.figure(figsize=(12, 6))
    metrics_df = pd.DataFrame(overall_metrics, index=label_cols)
    metrics_df.plot(kind='bar', width=0.8, ax=plt.gca(), legend=True)
    plt.title('Model Performance Metrics by Scheme', fontsize=14, fontweight='bold')
    plt.xlabel('Scheme ID')
    plt.ylabel('Score')
    plt.ylim([0, 1.1])
    plt.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig('static/plots/model_performance.png', dpi=100, bbox_inches='tight')
    plt.close()
    print("  ✓ Model performance comparison plot")
except Exception as e:
    print(f"  ⚠ Warning: Could not create model performance plot: {e}")
    plt.close('all')

# 6. Category distribution
try:
    plt.figure(figsize=(8, 6))
    category_counts = data['category'].value_counts()
    plt.pie(category_counts.values, labels=category_counts.index, autopct='%1.1f%%', startangle=90)
    plt.title('Category Distribution', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig('static/plots/category_distribution.png', dpi=100, bbox_inches='tight')
    plt.close()
    print("  ✓ Category distribution plot")
except Exception as e:
    print(f"  ⚠ Warning: Could not create category plot: {e}")
    plt.close('all')

# 7. Location distribution
try:
    plt.figure(figsize=(10, 6))
    location_counts = data['location'].value_counts()
    plt.bar(range(len(location_counts)), location_counts.values, color='skyblue', edgecolor='navy')
    plt.xticks(range(len(location_counts)), location_counts.index, rotation=45, ha='right')
    plt.title('Location Distribution', fontsize=14, fontweight='bold')
    plt.xlabel('Location')
    plt.ylabel('Count')
    for i, v in enumerate(location_counts.values):
        plt.text(i, v + 20, str(v), ha='center')
    plt.tight_layout()
    plt.savefig('static/plots/location_distribution.png', dpi=100, bbox_inches='tight')
    plt.close()
    print("  ✓ Location distribution plot")
except Exception as e:
    print(f"  ⚠ Warning: Could not create location plot: {e}")
    plt.close('all')

# 8. Education distribution
try:
    plt.figure(figsize=(8, 6))
    education_counts = data['education'].value_counts()
    plt.pie(education_counts.values, labels=education_counts.index, autopct='%1.1f%%', startangle=45)
    plt.title('Education Level Distribution', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig('static/plots/education_distribution.png', dpi=100, bbox_inches='tight')
    plt.close()
    print("  ✓ Education distribution plot")
except Exception as e:
    print(f"  ⚠ Warning: Could not create education plot: {e}")
    plt.close('all')

print("\n✓ All visualizations created successfully!")

# Initialize utilities
pdf_generator = PDFReportGenerator()
explanation_generator = ExplanationGenerator()

print("\n" + "="*80)
print("✓ INITIALIZATION COMPLETE - Starting Flask Web Server")
print("="*80 + "\n")

# Flask App
app = Flask(__name__)

# Enhanced HTML Template with Visualizations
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
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        .main-container { 
            background: rgba(255, 255, 255, 0.98); 
            border-radius: 20px; 
            box-shadow: 0 15px 50px rgba(0,0,0,0.4); 
            margin: 30px auto; 
            padding: 40px; 
            max-width: 1400px; 
        }
        .header-section { 
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
            color: white; 
            padding: 40px; 
            border-radius: 15px; 
            margin-bottom: 40px; 
            text-align: center; 
            box-shadow: 0 8px 20px rgba(0,0,0,0.2);
        }
        .header-section h1 { font-size: 2.5em; font-weight: bold; margin-bottom: 10px; }
        .header-section p { font-size: 1.2em; opacity: 0.9; }
        .form-section { 
            background: white; 
            padding: 35px; 
            border-radius: 15px; 
            box-shadow: 0 5px 20px rgba(0,0,0,0.1); 
            margin-bottom: 40px; 
        }
        .scheme-card { 
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            border-left: 6px solid #28a745; 
            padding: 25px; 
            margin-bottom: 20px; 
            border-radius: 12px; 
            box-shadow: 0 4px 15px rgba(0,0,0,0.15); 
            transition: transform 0.2s;
        }
        .scheme-card:hover { transform: translateY(-5px); box-shadow: 0 8px 25px rgba(0,0,0,0.2); }
        .confidence-badge { 
            font-size: 1.2em; 
            font-weight: bold; 
            padding: 10px 20px; 
            border-radius: 25px; 
            box-shadow: 0 4px 10px rgba(0,0,0,0.2);
        }
        .btn-predict { 
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
            border: none; 
            padding: 15px 50px; 
            font-size: 1.2em; 
            font-weight: bold; 
            box-shadow: 0 6px 15px rgba(102, 126, 234, 0.4);
            transition: all 0.3s;
        }
        .btn-predict:hover { 
            transform: translateY(-3px); 
            box-shadow: 0 10px 25px rgba(102, 126, 234, 0.6); 
        }
        .viz-section {
            background: white;
            padding: 30px;
            border-radius: 15px;
            box-shadow: 0 5px 20px rgba(0,0,0,0.1);
            margin-top: 40px;
        }
        .viz-card {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 10px;
            margin-bottom: 20px;
            box-shadow: 0 3px 10px rgba(0,0,0,0.1);
        }
        .viz-card img {
            border-radius: 8px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        }
        .metric-box {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 10px;
            text-align: center;
            margin-bottom: 20px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        }
        .metric-box h3 { font-size: 2.5em; margin: 10px 0; }
        .metric-box p { font-size: 1em; opacity: 0.9; margin: 0; }
    </style>
</head>
<body>
    <div class="container-fluid">
        <div class="main-container">
            <div class="header-section">
                <h1><i class="fas fa-brain"></i> AIML Government Scheme Predictor</h1>
                <p class="lead mb-0">Machine Learning-Powered Eligibility Prediction System</p>
                <p class="mt-2"><i class="fas fa-check-circle"></i> Trained on 5,000 samples with {{ avg_accuracy }}% accuracy</p>
            </div>

            <div class="form-section">
                <h3 class="text-center mb-4"><i class="fas fa-user-edit"></i> Enter Applicant Details</h3>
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
                    <i class="fas fa-check-circle"></i> Eligible Schemes Found: {{ eligible_schemes|length }} out of 7
                </h3>
                
                {% for pred in eligible_schemes %}
                <div class="scheme-card">
                    <div class="row align-items-center">
                        <div class="col-md-9">
                            <h4 class="mb-2"><i class="fas fa-award"></i> {{ pred.scheme_id }}: {{ pred.scheme_name }}</h4>
                            <p class="text-muted mb-0"><i class="fas fa-info-circle"></i> {{ pred.explanation }}</p>
                        </div>
                        <div class="col-md-3 text-end">
                            <span class="badge confidence-badge bg-success">
                                <i class="fas fa-chart-line"></i> {{ "%.1f"|format(pred.probability) }}%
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
                <div class="alert alert-warning text-center" style="padding: 30px;">
                    <h4><i class="fas fa-exclamation-triangle"></i> No Eligible Schemes Found</h4>
                    <p class="mb-0">Based on the provided profile, you don't currently meet the eligibility criteria for any schemes. Try adjusting the parameters or check back later for updated schemes.</p>
                </div>
                {% endif %}

                <div class="mt-5">
                    <h4 class="mb-4"><i class="fas fa-chart-bar"></i> Complete Prediction Analysis</h4>
                    <div class="table-responsive">
                        <table class="table table-hover table-bordered">
                            <thead class="table-dark">
                                <tr>
                                    <th><i class="fas fa-hashtag"></i> Scheme ID</th>
                                    <th><i class="fas fa-file-signature"></i> Scheme Name</th>
                                    <th><i class="fas fa-percentage"></i> Confidence Score</th>
                                    <th><i class="fas fa-check"></i> Eligibility Status</th>
                                </tr>
                            </thead>
                            <tbody>
                                {% for pred in predictions %}
                                <tr>
                                    <td><strong>{{ pred.scheme_id }}</strong></td>
                                    <td>{{ pred.scheme_name }}</td>
                                    <td>
                                        <div class="progress" style="height: 30px;">
                                            <div class="progress-bar {% if pred.probability > 50 %}bg-success{% else %}bg-secondary{% endif %}" 
                                                 role="progressbar" style="width: {{ pred.probability }}%" 
                                                 aria-valuenow="{{ pred.probability }}" aria-valuemin="0" aria-valuemax="100">
                                                <strong>{{ "%.1f"|format(pred.probability) }}%</strong>
                                            </div>
                                        </div>
                                    </td>
                                    <td class="text-center">
                                        {% if pred.eligible and pred.probability > 50 %}
                                        <span class="badge bg-success" style="font-size: 1em; padding: 8px 15px;">
                                            <i class="fas fa-check-circle"></i> ELIGIBLE
                                        </span>
                                        {% else %}
                                        <span class="badge bg-secondary" style="font-size: 1em; padding: 8px 15px;">
                                            <i class="fas fa-times-circle"></i> NOT ELIGIBLE
                                        </span>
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

            <!-- ML Training & Data Visualization Section -->
            <div class="viz-section">
                <h3 class="text-center mb-4">
                    <i class="fas fa-chart-pie"></i> ML Model Training & Data Insights
                </h3>
                
                <!-- Performance Metrics -->
                <div class="row mb-4">
                    <div class="col-md-3">
                        <div class="metric-box">
                            <p>Average Accuracy</p>
                            <h3>{{ avg_accuracy }}%</h3>
                        </div>
                    </div>
                    <div class="col-md-3">
                        <div class="metric-box" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">
                            <p>Total Samples</p>
                            <h3>5,000</h3>
                        </div>
                    </div>
                    <div class="col-md-3">
                        <div class="metric-box" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);">
                            <p>Features</p>
                            <h3>8</h3>
                        </div>
                    </div>
                    <div class="col-md-3">
                        <div class="metric-box" style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);">
                            <p>Schemes</p>
                            <h3>7</h3>
                        </div>
                    </div>
                </div>

                <h4 class="mb-3"><i class="fas fa-robot"></i> Model Performance Comparison</h4>
                <div class="viz-card">
                    <img src="{{ url_for('static', filename='plots/model_performance.png') }}" class="img-fluid" alt="Model Performance">
                </div>

                <h4 class="mb-3 mt-4"><i class="fas fa-database"></i> Dataset Distribution Analysis</h4>
                <div class="row">
                    <div class="col-md-6 mb-4">
                        <div class="viz-card">
                            <h5 class="text-center mb-3">Age Distribution</h5>
                            <img src="{{ url_for('static', filename='plots/age_distribution.png') }}" class="img-fluid" alt="Age Distribution">
                        </div>
                    </div>
                    <div class="col-md-6 mb-4">
                        <div class="viz-card">
                            <h5 class="text-center mb-3">Income Distribution</h5>
                            <img src="{{ url_for('static', filename='plots/income_distribution.png') }}" class="img-fluid" alt="Income Distribution">
                        </div>
                    </div>
                    <div class="col-md-6 mb-4">
                        <div class="viz-card">
                            <h5 class="text-center mb-3">Occupation Frequency</h5>
                            <img src="{{ url_for('static', filename='plots/occupation_freq.png') }}" class="img-fluid" alt="Occupation Frequency">
                        </div>
                    </div>
                    <div class="col-md-6 mb-4">
                        <div class="viz-card">
                            <h5 class="text-center mb-3">Scheme Eligibility Distribution</h5>
                            <img src="{{ url_for('static', filename='plots/scheme_eligibility.png') }}" class="img-fluid" alt="Scheme Eligibility">
                        </div>
                    </div>
                    <div class="col-md-6 mb-4">
                        <div class="viz-card">
                            <h5 class="text-center mb-3">Category Distribution</h5>
                            <img src="{{ url_for('static', filename='plots/category_distribution.png') }}" class="img-fluid" alt="Category Distribution">
                        </div>
                    </div>
                    <div class="col-md-6 mb-4">
                        <div class="viz-card">
                            <h5 class="text-center mb-3">Education Level Distribution</h5>
                            <img src="{{ url_for('static', filename='plots/education_distribution.png') }}" class="img-fluid" alt="Education Distribution">
                        </div>
                    </div>
                    <div class="col-md-12 mb-4">
                        <div class="viz-card">
                            <h5 class="text-center mb-3">Location Distribution</h5>
                            <img src="{{ url_for('static', filename='plots/location_distribution.png') }}" class="img-fluid" alt="Location Distribution">
                        </div>
                    </div>
                </div>
            </div>

            <div class="text-center mt-5 text-muted">
                <p><i class="fas fa-info-circle"></i> AI/ML-based prediction system trained on synthetic data. Always verify eligibility with official government sources.</p>
                <p class="mb-0"><i class="fas fa-copyright"></i> 2025 AIML Government Scheme Predictor | Powered by Machine Learning</p>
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
    
    return render_template_string(
        HTML_TEMPLATE, 
        predictions=predictions, 
        eligible_schemes=eligible_schemes, 
        form_data=form_data, 
        predictions_json=predictions_json,
        avg_accuracy=f"{avg_accuracy*100:.2f}"
    )

@app.route('/download_pdf', methods=['POST'])
def download_pdf():
    form_data = {k: request.form.get(k) for k in ["age","income","occupation","category","location","education","family_size","years_experience"]}
    predictions_json = request.form.get('predictions_json', '[]')
    predictions = json.loads(predictions_json)
    pdf_buffer = pdf_generator.generate_detailed_report(form_data, predictions)
    return send_file(pdf_buffer, as_attachment=True, download_name='Scheme_Eligibility_Report.pdf', mimetype='application/pdf')

if __name__ == '__main__':
    print("\n🚀 Application ready! Open your browser to: http://localhost:8000\n")
    app.run(debug=False, port=8000, host='0.0.0.0')
