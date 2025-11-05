"""
Data Generation Module
Generates realistic synthetic data for government scheme eligibility prediction
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split

class DataGenerator:
    """Generate synthetic data for government schemes with realistic distributions"""
    
    def __init__(self, n_samples=5000, random_state=42):
        self.n_samples = n_samples
        self.random_state = random_state
        np.random.seed(random_state)
        
    def generate_data(self):
        """Generate synthetic dataset with correlated features"""
        # Generate age with more realistic distribution
        ages = np.concatenate([
            np.random.normal(25, 8, int(self.n_samples * 0.3)),  # Young adults
            np.random.normal(45, 12, int(self.n_samples * 0.5)),  # Middle-aged
            np.random.normal(70, 8, int(self.n_samples * 0.2))    # Seniors
        ])
        ages = np.clip(ages, 0, 100).astype(int)
        np.random.shuffle(ages)
        ages = ages[:self.n_samples]
        
        # Generate income with age correlation
        base_income = np.where(
            ages < 25, np.random.gamma(2, 50000, self.n_samples),
            np.where(ages < 60, np.random.gamma(4, 80000, self.n_samples),
                     np.random.gamma(2, 60000, self.n_samples))
        )
        incomes = np.clip(base_income, 0, 1500000)
        
        # Generate occupations based on age
        occupations = []
        occupation_types = ["Student", "Farmer", "Cultivator", "Entrepreneur", 
                           "MSME", "Self-Employed", "Salaried", "Retired"]
        
        for age in ages:
            if age < 25:
                occupations.append(np.random.choice(
                    ["Student", "Self-Employed"], p=[0.8, 0.2]))
            elif age < 60:
                occupations.append(np.random.choice(
                    ["Farmer", "Cultivator", "Entrepreneur", "MSME", 
                     "Self-Employed", "Salaried"], p=[0.15, 0.1, 0.15, 0.15, 0.25, 0.2]))
            else:
                occupations.append(np.random.choice(
                    ["Retired", "Farmer", "Self-Employed"], p=[0.6, 0.25, 0.15]))
        
        # Generate categories with realistic distribution
        categories = np.random.choice(
            ["Women", "General", "SC", "ST", "OBC"], 
            size=self.n_samples, 
            p=[0.25, 0.30, 0.15, 0.10, 0.20]
        )
        
        # Generate locations
        locations = np.random.choice(
            ["Telangana", "Karnataka", "Delhi", "Maharashtra", "Tamil Nadu"],
            size=self.n_samples,
            p=[0.25, 0.20, 0.15, 0.25, 0.15]
        )
        
        # Generate education level (new feature)
        education_levels = []
        for age, occ in zip(ages, occupations):
            if occ == "Student":
                education_levels.append(np.random.choice(
                    ["High School", "Undergraduate", "Graduate"], p=[0.4, 0.5, 0.1]))
            elif occ in ["Farmer", "Cultivator"]:
                education_levels.append(np.random.choice(
                    ["Primary", "High School", "Undergraduate"], p=[0.5, 0.4, 0.1]))
            else:
                education_levels.append(np.random.choice(
                    ["High School", "Undergraduate", "Graduate", "Postgraduate"], 
                    p=[0.2, 0.4, 0.3, 0.1]))
        
        # Generate family size (new feature)
        family_sizes = np.random.choice([1, 2, 3, 4, 5, 6, 7, 8], 
                                       size=self.n_samples,
                                       p=[0.05, 0.15, 0.20, 0.25, 0.20, 0.10, 0.03, 0.02])
        
        # Generate years of experience
        years_experience = np.where(
            ages < 25, np.random.randint(0, 3, self.n_samples),
            np.where(ages < 60, np.random.randint(0, 35, self.n_samples),
                     np.random.randint(10, 45, self.n_samples))
        )
        years_experience = np.minimum(years_experience, ages - 18)
        years_experience = np.maximum(years_experience, 0)
        
        # Create DataFrame
        df = pd.DataFrame({
            'age': ages,
            'income': incomes,
            'occupation': occupations,
            'category': categories,
            'location': locations,
            'education': education_levels,
            'family_size': family_sizes,
            'years_experience': years_experience
        })
        
        # Generate labels for each scheme
        df = self._generate_labels(df)
        
        return df
    
    def _generate_labels(self, df):
        """Generate eligibility labels for each government scheme"""
        
        # S001: PM-KISAN (Farmer Income Support)
        # Farmers/Cultivators with income <= 250000
        df['S001'] = ((df['occupation'].isin(['Farmer', 'Cultivator'])) & 
                      (df['income'] <= 250000)).astype(int)
        
        # S002: National Scholarship for Students
        # Students aged 14-25 with income <= 300000
        df['S002'] = ((df['age'] >= 14) & (df['age'] <= 25) & 
                      (df['occupation'] == 'Student') & 
                      (df['income'] <= 300000)).astype(int)
        
        # S003: Women Entrepreneurship Program
        # Women category in business/entrepreneurship
        df['S003'] = ((df['category'] == 'Women') & 
                      (df['occupation'].isin(['Entrepreneur', 'MSME', 'Self-Employed']))).astype(int)
        
        # S004: Senior Citizen Pension Yojana
        # Age >= 60 with income <= 600000
        df['S004'] = ((df['age'] >= 60) & (df['income'] <= 600000)).astype(int)
        
        # S005: Telangana State Skill Mission
        # Age 18-35 in Telangana
        df['S005'] = ((df['age'] >= 18) & (df['age'] <= 35) & 
                      (df['location'] == 'Telangana')).astype(int)
        
        # S006: SC/ST Welfare Scheme (New)
        # SC/ST category with income <= 400000
        df['S006'] = ((df['category'].isin(['SC', 'ST'])) & 
                      (df['income'] <= 400000)).astype(int)
        
        # S007: MSME Support Scheme (New)
        # MSME/Entrepreneur with income <= 500000
        df['S007'] = ((df['occupation'].isin(['MSME', 'Entrepreneur'])) & 
                      (df['income'] <= 500000)).astype(int)
        
        return df
    
    def get_train_test_split(self, df, test_size=0.2):
        """Split data into training and testing sets"""
        feature_cols = ['age', 'income', 'occupation', 'category', 'location', 
                       'education', 'family_size', 'years_experience']
        label_cols = ['S001', 'S002', 'S003', 'S004', 'S005', 'S006', 'S007']
        
        X = df[feature_cols]
        y = df[label_cols]
        
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=self.random_state, stratify=y['S001']
        )
        
        return X_train, X_test, y_train, y_test, feature_cols, label_cols
    
    def get_feature_statistics(self, df):
        """Get statistical summary of features"""
        stats = {
            'total_samples': len(df),
            'age_stats': {
                'mean': df['age'].mean(),
                'median': df['age'].median(),
                'std': df['age'].std()
            },
            'income_stats': {
                'mean': df['income'].mean(),
                'median': df['income'].median(),
                'std': df['income'].std()
            },
            'occupation_distribution': df['occupation'].value_counts().to_dict(),
            'category_distribution': df['category'].value_counts().to_dict(),
            'location_distribution': df['location'].value_counts().to_dict(),
            'education_distribution': df['education'].value_counts().to_dict(),
            'scheme_eligibility': {
                col: int(df[col].sum()) for col in df.columns if col.startswith('S')
            }
        }
        return stats


if __name__ == "__main__":
    # Test data generation
    generator = DataGenerator(n_samples=5000)
    data = generator.generate_data()
    
    print("Dataset Shape:", data.shape)
    print("\nFirst few rows:")
    print(data.head())
    
    print("\nDataset Statistics:")
    stats = generator.get_feature_statistics(data)
    print(f"Total Samples: {stats['total_samples']}")
    print(f"Age Mean: {stats['age_stats']['mean']:.2f}")
    print(f"Income Mean: ₹{stats['income_stats']['mean']:.2f}")
    print("\nScheme Eligibility Counts:")
    for scheme, count in stats['scheme_eligibility'].items():
        print(f"  {scheme}: {count}")
