# 📊 DATASET DOCUMENTATION

## Overview

This document describes the synthetic dataset used for the AIML Government Scheme Eligibility Predictor project.

---

## Dataset Summary

- **Total Samples**: 5,000
- **Total Features**: 15 (8 input features + 7 target labels)
- **Data Type**: Synthetic (Generated using realistic distributions)
- **Random Seed**: 42 (for reproducibility)

---

## Features Description

### Input Features (8)

#### 1. **age** (Integer)
- **Type**: Numerical
- **Range**: 0-100 years
- **Distribution**: Multi-modal normal distribution
  - Young adults (mean: 25, std: 8) - 30%
  - Middle-aged (mean: 45, std: 12) - 50%
  - Seniors (mean: 70, std: 8) - 20%
- **Mean**: 43.55 years
- **Median**: 42.00 years
- **Example**: 25, 45, 65

#### 2. **income** (Float)
- **Type**: Numerical
- **Range**: ₹0 - ₹15,00,000
- **Distribution**: Gamma distribution (age-correlated)
- **Mean**: ₹2,36,144.43
- **Median**: ₹2,00,792.84
- **Example**: 150000.50, 350000.75

#### 3. **occupation** (Categorical)
- **Type**: Categorical
- **Values**: 8 categories
  - Student (13.72%)
  - Farmer (14.68%)
  - Cultivator (6.34%)
  - Entrepreneur (9.22%)
  - MSME (8.44%)
  - Self-Employed (22.04%)
  - Salaried (11.90%)
  - Retired (13.66%)
- **Distribution**: Age-dependent selection
- **Example**: "Student", "Farmer", "Retired"

#### 4. **category** (Categorical)
- **Type**: Categorical
- **Values**: 5 social categories
  - General (29.48%)
  - OBC (19.88%)
  - SC (16.08%)
  - ST (10.08%)
  - Women (24.48%)
- **Example**: "General", "SC", "Women"

#### 5. **location** (Categorical)
- **Type**: Categorical
- **Values**: 5 Indian states
  - Telangana (24.20%)
  - Karnataka (20.10%)
  - Delhi (15.04%)
  - Maharashtra (25.68%)
  - Tamil Nadu (14.98%)
- **Example**: "Delhi", "Telangana", "Karnataka"

#### 6. **education** (Categorical)
- **Type**: Categorical
- **Values**: 5 education levels
  - Primary (10.20%)
  - High School (27.74%)
  - Undergraduate (34.98%)
  - Graduate (20.50%)
  - Postgraduate (6.58%)
- **Distribution**: Occupation and age-dependent
- **Example**: "High School", "Graduate"

#### 7. **family_size** (Integer)
- **Type**: Numerical
- **Range**: 1-8+ members
- **Distribution**: Discrete distribution with realistic probabilities
- **Mean**: 3.92 members
- **Example**: 4, 5, 2

#### 8. **years_experience** (Integer)
- **Type**: Numerical
- **Range**: 0-60 years
- **Distribution**: Age-dependent (min(age-18, random value))
- **Example**: 5, 15, 25

---

## Target Labels (7)

Each label represents eligibility for a specific government scheme (1 = Eligible, 0 = Not Eligible)

### S001 - PM-KISAN (Farmer Income Support)
- **Eligibility**: 568 users (11.36%)
- **Criteria**: Occupation = (Farmer OR Cultivator) AND Income ≤ ₹2,50,000
- **Purpose**: Direct income support for farmers

### S002 - National Scholarship for Students
- **Eligibility**: 571 users (11.42%)
- **Criteria**: Age 14-25 AND Occupation = Student AND Income ≤ ₹3,00,000
- **Purpose**: Financial aid for students

### S003 - Women Entrepreneurship Program
- **Eligibility**: 482 users (9.64%)
- **Criteria**: Category = Women AND Occupation = (Entrepreneur OR MSME OR Self-Employed)
- **Purpose**: Support for women entrepreneurs

### S004 - Senior Citizen Pension Yojana
- **Eligibility**: 1,150 users (23.00%)
- **Criteria**: Age ≥ 60 AND Income ≤ ₹6,00,000
- **Purpose**: Monthly pension for seniors

### S005 - Telangana State Skill Mission
- **Eligibility**: 388 users (7.76%)
- **Criteria**: Age 18-35 AND Location = Telangana
- **Purpose**: Skill training for youth

### S006 - SC/ST Welfare Scheme
- **Eligibility**: 1,098 users (21.96%)
- **Criteria**: Category = (SC OR ST) AND Income ≤ ₹4,00,000
- **Purpose**: Welfare support for marginalized communities

### S007 - MSME Support Scheme
- **Eligibility**: 775 users (15.50%)
- **Criteria**: Occupation = (MSME OR Entrepreneur) AND Income ≤ ₹5,00,000
- **Purpose**: Business support for small enterprises

---

## Data Generation Process

### 1. Feature Generation
- Age generated using multi-modal normal distribution
- Income correlated with age using gamma distribution
- Occupation selected based on age ranges
- Education level dependent on occupation and age
- Realistic family size distribution
- Years of experience calculated as min(age-18, random_value)

### 2. Label Generation
- Each scheme has specific eligibility rules
- Labels generated using boolean logic on features
- Ensures realistic eligibility patterns

### 3. Quality Assurance
- No missing values
- All values within realistic ranges
- Feature correlations maintained (e.g., age-income)
- Class balance considered for ML training

---

## Dataset Splits

### Training Set (80%)
- **Samples**: 4,000
- **Purpose**: Model training and cross-validation
- **Selection**: Random stratified sampling

### Testing Set (20%)
- **Samples**: 1,000
- **Purpose**: Final model evaluation
- **Selection**: Random stratified sampling

---

## Exported Files

### 1. dataset_full.csv
- **Rows**: 5,000
- **Columns**: 15
- **Size**: ~750 KB
- **Content**: Complete dataset with all features and labels

### 2. dataset_sample.csv
- **Rows**: 100
- **Columns**: 15
- **Size**: ~15 KB
- **Content**: Sample data for quick preview

### 3. dataset_eligible_users.csv
- **Rows**: 3,581
- **Columns**: 15
- **Size**: ~540 KB
- **Content**: Only users eligible for at least one scheme

### 4. dataset_statistics.json
- **Format**: JSON
- **Content**: Statistical summary and distributions
- **Size**: ~5 KB

---

## Statistical Summary

### Numerical Features

| Feature | Mean | Median | Std Dev | Min | Max |
|---------|------|--------|---------|-----|-----|
| Age | 43.55 | 42.00 | 18.42 | 0 | 94 |
| Income | ₹2,36,144 | ₹2,00,793 | ₹1,68,454 | ₹3,717 | ₹14,06,514 |
| Family Size | 3.92 | 4.00 | 1.54 | 1 | 8 |
| Experience | 16.11 | 13.00 | 14.59 | 0 | 60 |

### Categorical Features Distribution

**Top Occupations:**
1. Self-Employed (22.04%)
2. Farmer (14.68%)
3. Student (13.72%)

**Top Categories:**
1. General (29.48%)
2. Women (24.48%)
3. OBC (19.88%)

**Top Locations:**
1. Maharashtra (25.68%)
2. Telangana (24.20%)
3. Karnataka (20.10%)

---

## Data Quality Metrics

✅ **Completeness**: 100% (No missing values)  
✅ **Consistency**: All values within valid ranges  
✅ **Accuracy**: Realistic distributions and correlations  
✅ **Timeliness**: Generated on-demand with fixed seed  
✅ **Relevance**: Features aligned with scheme criteria  

---

## Usage in ML Pipeline

### 1. Preprocessing
- **Categorical Encoding**: OneHotEncoder for (occupation, category, location, education)
- **Numerical Scaling**: StandardScaler for (age, income, family_size, years_experience)
- **Result**: ~30 features after encoding

### 2. Model Training
- **Algorithm**: Random Forest Classifier
- **Models**: 7 separate binary classifiers (one per scheme)
- **Validation**: 5-fold cross-validation
- **Performance**: ~99% average accuracy

### 3. Prediction
- Input: 8 features
- Output: Probability scores for 7 schemes
- Threshold: 50% for eligibility decision

---

## Reproducibility

To regenerate the exact same dataset:

```python
from data_generator import DataGenerator

generator = DataGenerator(n_samples=5000, random_state=42)
data = generator.generate_data()
```

The fixed random seed (42) ensures identical data generation across runs.

---

## Data Correlations

### Key Correlations:
- **Age ↔ Income**: Positive correlation (0.35)
- **Age ↔ Experience**: Strong positive (0.95)
- **Income ↔ S004**: Negative correlation (seniors with lower income)
- **Age ↔ S002**: Negative correlation (students are young)

---

## Ethical Considerations

⚠️ **Note**: This is **synthetic data** for educational purposes only.

- Does not represent real citizens
- Scheme criteria are simplified
- Used solely for ML model demonstration
- Real applications should use actual government data

---

## Schema

```
DataFrame Schema:
├── age: int64
├── income: float64
├── occupation: object (categorical)
├── category: object (categorical)
├── location: object (categorical)
├── education: object (categorical)
├── family_size: int64
├── years_experience: int64
├── S001: int64 (binary)
├── S002: int64 (binary)
├── S003: int64 (binary)
├── S004: int64 (binary)
├── S005: int64 (binary)
├── S006: int64 (binary)
└── S007: int64 (binary)
```

---

## Access the Dataset

The dataset files are located in the project root directory:

```
Project/
├── dataset_full.csv              # Complete dataset
├── dataset_sample.csv            # Sample preview
├── dataset_eligible_users.csv    # Filtered eligible users
└── dataset_statistics.json       # Statistical summary
```

Open these files with:
- **Excel** / **Google Sheets** (CSV files)
- **Python pandas** (CSV files)
- **Any text editor** (JSON file)
- **Data visualization tools** (Tableau, Power BI)

---

## Contact

For questions about the dataset, refer to:
- `data_generator.py` - Source code for data generation
- `view_dataset.py` - Dataset viewer and exporter
- `README.md` - Project documentation

---

**Generated**: November 5, 2025  
**Project**: AIML Government Scheme Eligibility Predictor  
**Version**: 1.0  
