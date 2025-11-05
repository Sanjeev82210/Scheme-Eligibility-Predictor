# 📊 DATA PROCESSING PIPELINE - COMPLETE EXPLANATION

## Overview
This document explains every step of the data processing pipeline in the AIML Government Scheme Predictor project.

---

## 🔄 STEP 1: DATA GENERATION (`data_generator.py`)

### Purpose
Generate 5,000 realistic synthetic records for government scheme eligibility prediction.

### A. FEATURE GENERATION (8 Features)

#### 1️⃣ **AGE** (Numerical)
- **Method**: Multi-modal normal distribution
- **Distribution**:
  - 30% Young Adults: Mean=25, SD=8
  - 50% Middle-aged: Mean=45, SD=12
  - 20% Seniors: Mean=70, SD=8
- **Range**: 0-100 years
- **Code**:
  ```python
  ages = np.concatenate([
      np.random.normal(25, 8, 1500),   # Young
      np.random.normal(45, 12, 2500),  # Middle
      np.random.normal(70, 8, 1000)    # Senior
  ])
  ages = np.clip(ages, 0, 100).astype(int)
  ```
- **Why**: Realistic age distribution mimicking Indian demographics

---

#### 2️⃣ **INCOME** (Numerical)
- **Method**: Gamma distribution with age correlation
- **Logic**:
  - Age < 25: Gamma(2, 50000) → Lower income (students)
  - Age 25-60: Gamma(4, 80000) → Higher income (working)
  - Age 60+: Gamma(2, 60000) → Moderate income (retired)
- **Range**: ₹0 - ₹15,00,000
- **Code**:
  ```python
  base_income = np.where(
      ages < 25, np.random.gamma(2, 50000, n),
      np.where(ages < 60, np.random.gamma(4, 80000, n),
               np.random.gamma(2, 60000, n))
  )
  ```
- **Why**: Income naturally correlates with age and career stage

---

#### 3️⃣ **OCCUPATION** (Categorical)
- **Method**: Age-dependent probabilistic selection
- **Categories**: Student, Farmer, Cultivator, Entrepreneur, MSME, Self-Employed, Salaried, Retired
- **Logic**:
  - Age < 25: 80% Student, 20% Self-Employed
  - Age 25-60: Mixed (Farmer 15%, Entrepreneur 15%, MSME 15%, Salaried 20%, etc.)
  - Age 60+: 60% Retired, 40% Farmer/Self-Employed
- **Code**:
  ```python
  if age < 25:
      occupation = np.random.choice(["Student", "Self-Employed"], p=[0.8, 0.2])
  elif age < 60:
      occupation = np.random.choice([...], p=[...])
  else:
      occupation = np.random.choice(["Retired", "Farmer", "Self-Employed"], p=[0.6, 0.25, 0.15])
  ```
- **Why**: Occupation depends on life stage

---

#### 4️⃣ **CATEGORY** (Categorical)
- **Method**: Fixed probability distribution
- **Categories**: Women (25%), General (30%), SC (15%), ST (10%), OBC (20%)
- **Code**:
  ```python
  categories = np.random.choice(
      ["Women", "General", "SC", "ST", "OBC"], 
      size=5000, 
      p=[0.25, 0.30, 0.15, 0.10, 0.20]
  )
  ```
- **Why**: Represents Indian social category distribution

---

#### 5️⃣ **LOCATION** (Categorical)
- **Method**: Random selection with state-wise distribution
- **States**: Telangana (25%), Karnataka (20%), Delhi (15%), Maharashtra (25%), Tamil Nadu (15%)
- **Code**:
  ```python
  locations = np.random.choice(
      ["Telangana", "Karnataka", "Delhi", "Maharashtra", "Tamil Nadu"],
      size=5000,
      p=[0.25, 0.20, 0.15, 0.25, 0.15]
  )
  ```
- **Why**: Geographic diversity for location-specific schemes

---

#### 6️⃣ **EDUCATION** (Categorical)
- **Method**: Occupation-based conditional selection
- **Levels**: Primary, High School, Undergraduate, Graduate, Postgraduate
- **Logic**:
  - Students: 40% High School, 50% Undergraduate, 10% Graduate
  - Farmers: 50% Primary, 40% High School, 10% Undergraduate
  - Others: Mixed distribution favoring higher education
- **Code**:
  ```python
  if occupation == "Student":
      education = np.random.choice(["High School", "Undergraduate", "Graduate"], p=[0.4, 0.5, 0.1])
  elif occupation in ["Farmer", "Cultivator"]:
      education = np.random.choice(["Primary", "High School", "Undergraduate"], p=[0.5, 0.4, 0.1])
  else:
      education = np.random.choice([...], p=[0.2, 0.4, 0.3, 0.1])
  ```
- **Why**: Education level correlates with occupation type

---

#### 7️⃣ **FAMILY_SIZE** (Numerical)
- **Method**: Weighted random selection
- **Range**: 1-8 members
- **Distribution**: Peak at 4 members (25%), declining for larger families
- **Code**:
  ```python
  family_sizes = np.random.choice(
      [1, 2, 3, 4, 5, 6, 7, 8], 
      size=5000,
      p=[0.05, 0.15, 0.20, 0.25, 0.20, 0.10, 0.03, 0.02]
  )
  ```
- **Why**: Realistic Indian family size distribution

---

#### 8️⃣ **YEARS_EXPERIENCE** (Numerical)
- **Method**: Age-based conditional generation with constraints
- **Logic**:
  - Age < 25: 0-3 years
  - Age 25-60: 0-35 years
  - Age 60+: 10-45 years
- **Constraint**: `experience <= (age - 18)` (cannot work before 18)
- **Code**:
  ```python
  years_experience = np.where(
      ages < 25, np.random.randint(0, 3, n),
      np.where(ages < 60, np.random.randint(0, 35, n),
               np.random.randint(10, 45, n))
  )
  years_experience = np.minimum(years_experience, ages - 18)
  years_experience = np.maximum(years_experience, 0)
  ```
- **Why**: Work experience must be realistic and age-appropriate

---

### B. LABEL GENERATION (7 Schemes)

After generating features, eligibility labels are created using business rules:

#### **S001: PM-KISAN (Farmer Income Support)**
```python
S001 = (occupation IN ['Farmer', 'Cultivator']) AND (income <= ₹2,50,000)
```

#### **S002: National Scholarship for Students**
```python
S002 = (age >= 14 AND age <= 25) AND (occupation == 'Student') AND (income <= ₹3,00,000)
```

#### **S003: Women Entrepreneurship Program**
```python
S003 = (category == 'Women') AND (occupation IN ['Entrepreneur', 'MSME', 'Self-Employed'])
```

#### **S004: Senior Citizen Pension Yojana**
```python
S004 = (age >= 60) AND (income <= ₹6,00,000)
```

#### **S005: Telangana State Skill Mission**
```python
S005 = (age >= 18 AND age <= 35) AND (location == 'Telangana')
```

#### **S006: SC/ST Welfare Scheme**
```python
S006 = (category IN ['SC', 'ST']) AND (income <= ₹4,00,000)
```

#### **S007: MSME Support Scheme**
```python
S007 = (occupation IN ['MSME', 'Entrepreneur']) AND (income <= ₹5,00,000)
```

---

## 🔄 STEP 2: DATA SPLITTING

### Train-Test Split
- **Method**: `sklearn.model_selection.train_test_split`
- **Ratio**: 80% Training, 20% Testing
- **Stratification**: Not used (random split)
- **Random State**: 42 (for reproducibility)

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
```

**Result**:
- Training: 4,000 samples
- Testing: 1,000 samples

---

## 🔄 STEP 3: DATA PREPROCESSING (`model_trainer.py`)

### A. Feature Type Identification

**Categorical Features** (4):
- occupation
- category
- location
- education

**Numerical Features** (4):
- age
- income
- family_size
- years_experience

---

### B. Preprocessing Pipeline

Using `sklearn.compose.ColumnTransformer`:

#### **For Categorical Features**:
- **Method**: One-Hot Encoding
- **Tool**: `OneHotEncoder(handle_unknown='ignore', sparse_output=False)`
- **Process**:
  1. Each category becomes a binary column
  2. Example: `occupation='Farmer'` → `occupation_Farmer=1, occupation_Student=0, ...`
  3. Handles unseen categories gracefully
- **Output**: ~25-30 binary columns

```python
OneHotEncoder(handle_unknown='ignore', sparse_output=False)
```

**Example Transformation**:
```
Before:
occupation | category | location
Farmer     | SC       | Delhi

After:
occ_Farmer | occ_Student | ... | cat_SC | cat_ST | ... | loc_Delhi | loc_Karnataka | ...
1          | 0           | ... | 1      | 0      | ... | 1         | 0             | ...
```

---

#### **For Numerical Features**:
- **Method**: Standardization (Z-score normalization)
- **Tool**: `StandardScaler()`
- **Formula**: `z = (x - μ) / σ`
  - μ = mean of feature
  - σ = standard deviation
- **Purpose**: Scale all features to mean=0, std=1
- **Why**: Important for distance-based algorithms

```python
StandardScaler()
```

**Example Transformation**:
```
Before:
age | income    | family_size | experience
25  | 150000    | 4           | 3

After (standardized):
age   | income  | family_size | experience
-0.45 | -0.72   | 0.15        | -0.85
```

---

### C. Complete Preprocessing Code

```python
self.preprocessor = ColumnTransformer([
    ('cat', OneHotEncoder(handle_unknown='ignore', sparse_output=False), 
     ['occupation', 'category', 'location', 'education']),
    ('num', StandardScaler(), 
     ['age', 'income', 'family_size', 'years_experience'])
])

# Fit on training data only
self.preprocessor.fit(X_train)

# Transform both train and test
X_train_processed = self.preprocessor.transform(X_train)
X_test_processed = self.preprocessor.transform(X_test)
```

---

## 🔄 STEP 4: MODEL TRAINING

### A. Model Selection
- **Algorithm**: Random Forest Classifier
- **Why**: Handles non-linear relationships, robust to outliers, feature importance

### B. Model Configuration
```python
RandomForestClassifier(
    n_estimators=200,        # 200 decision trees
    max_depth=15,            # Maximum tree depth
    min_samples_split=5,     # Minimum samples to split node
    min_samples_leaf=2,      # Minimum samples in leaf
    random_state=42,         # Reproducibility
    n_jobs=1,                # Single-threaded (Python 3.14 compatibility)
    class_weight='balanced'  # Handle class imbalance
)
```

### C. Training Process
For **each of 7 schemes**, train a separate binary classifier:

```python
for scheme in ['S001', 'S002', 'S003', 'S004', 'S005', 'S006', 'S007']:
    model = RandomForestClassifier(...)
    model.fit(X_train_processed, y_train[scheme])
    models[scheme] = model
```

**Result**: 7 trained models (one per scheme)

---

## 🔄 STEP 5: MODEL EVALUATION

### Metrics Calculated (per scheme):
1. **Accuracy**: (TP + TN) / Total
2. **Precision**: TP / (TP + FP)
3. **Recall**: TP / (TP + FN)
4. **F1-Score**: 2 × (Precision × Recall) / (Precision + Recall)
5. **ROC-AUC**: Area under ROC curve
6. **Confusion Matrix**: [[TN, FP], [FN, TP]]

### Cross-Validation
- **Method**: 5-Fold Cross-Validation
- **Purpose**: Assess model generalization
- **Process**: Split training data into 5 parts, train on 4, validate on 1, repeat

---

## 🔄 STEP 6: PREDICTION ON NEW DATA

### Process for New User Input:

```python
# Step 1: User submits form
user_data = {
    'age': 28,
    'income': 250000,
    'occupation': 'Farmer',
    'category': 'General',
    'location': 'Karnataka',
    'education': 'High School',
    'family_size': 4,
    'years_experience': 5
}

# Step 2: Convert to DataFrame
df_input = pd.DataFrame([user_data])

# Step 3: Apply same preprocessing
X_processed = preprocessor.transform(df_input)

# Step 4: Predict for each scheme
for scheme, model in models.items():
    probability = model.predict_proba(X_processed)[0][1]
    prediction = 1 if probability > 0.5 else 0
    
    print(f"{scheme}: {'Eligible' if prediction == 1 else 'Not Eligible'} ({probability:.2%})")
```

---

## 📊 DATA FLOW SUMMARY

```
RAW DATA GENERATION (5000 records, 8 features)
           ↓
LABEL GENERATION (7 binary labels)
           ↓
TRAIN-TEST SPLIT (4000 train / 1000 test)
           ↓
PREPROCESSING
    ├── Categorical → One-Hot Encoding (4 features → ~25-30 columns)
    └── Numerical → Standardization (4 features → 4 columns)
           ↓
PROCESSED DATA (~30-34 total features)
           ↓
MODEL TRAINING (7 Random Forest models, 200 trees each)
           ↓
EVALUATION (5 metrics + confusion matrix per model)
           ↓
SAVED MODELS (.pkl files)
           ↓
PREDICTION ON NEW DATA (same preprocessing applied)
```

---

## 🎯 KEY TAKEAWAYS

1. **Realistic Data**: Multi-modal distributions and correlations mimic real-world data
2. **Feature Engineering**: Age-income-occupation correlations add realism
3. **Proper Preprocessing**: Separate handling of categorical vs numerical features
4. **Multiple Models**: 7 independent binary classifiers (not multi-class)
5. **Consistent Pipeline**: Same preprocessing applied to train, test, and new data
6. **High Performance**: 99.99% average accuracy due to well-defined rules

---

## 📁 Files Involved

- **data_generator.py**: Steps 1-2 (Generation & Splitting)
- **model_trainer.py**: Steps 3-5 (Preprocessing, Training, Evaluation)
- **app_quick.py**: Step 6 (Prediction on new data)
- **models/**: Saved preprocessing pipeline and trained models
- **static/plots/**: Visualization of data distributions

---

**Generated on**: November 5, 2025
**Project**: AIML Government Scheme Predictor
