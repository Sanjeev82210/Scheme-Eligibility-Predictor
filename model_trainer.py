"""
ML Model Training Module
Trains multiple ML models with hyperparameter tuning and comprehensive evaluation
"""

import pandas as pd
import numpy as np
import joblib
import json
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.model_selection import GridSearchCV, cross_val_score
from sklearn.metrics import (accuracy_score, precision_score, recall_score, 
                            f1_score, roc_auc_score, confusion_matrix, 
                            classification_report)
import warnings
warnings.filterwarnings('ignore')


class ModelTrainer:
    """Train and evaluate multiple ML models for scheme eligibility prediction"""
    
    def __init__(self, model_type='random_forest'):
        self.model_type = model_type
        self.models = {}
        self.preprocessor = None
        self.feature_cols = None
        self.label_cols = None
        self.evaluation_results = {}
        self.scheme_info = {
            "S001": "PM-KISAN (Farmer Income Support)",
            "S002": "National Scholarship for Students",
            "S003": "Women Entrepreneurship Program",
            "S004": "Senior Citizen Pension Yojana",
            "S005": "Telangana State Skill Mission",
            "S006": "SC/ST Welfare Scheme",
            "S007": "MSME Support Scheme"
        }
        
    def create_preprocessor(self, X_train):
        """Create preprocessing pipeline for categorical and numerical features"""
        categorical_cols = ['occupation', 'category', 'location', 'education']
        numerical_cols = ['age', 'income', 'family_size', 'years_experience']
        
        self.preprocessor = ColumnTransformer([
            ('cat', OneHotEncoder(handle_unknown='ignore', sparse_output=False), categorical_cols),
            ('num', StandardScaler(), numerical_cols)
        ])
        
        # Fit the preprocessor
        self.preprocessor.fit(X_train)
        return self.preprocessor
    
    def get_model(self, model_type=None):
        """Get ML model based on type"""
        if model_type is None:
            model_type = self.model_type
            
        if model_type == 'random_forest':
            return RandomForestClassifier(
                n_estimators=200,
                max_depth=15,
                min_samples_split=5,
                min_samples_leaf=2,
                random_state=42,
                n_jobs=1,  # Single-threaded for stability
                class_weight='balanced'
            )
        elif model_type == 'gradient_boosting':
            return GradientBoostingClassifier(
                n_estimators=150,
                learning_rate=0.1,
                max_depth=5,
                random_state=42
            )
        elif model_type == 'logistic_regression':
            return LogisticRegression(
                random_state=42,
                max_iter=1000,
                class_weight='balanced',
                n_jobs=-1
            )
        elif model_type == 'svm':
            return SVC(
                kernel='rbf',
                probability=True,
                random_state=42,
                class_weight='balanced'
            )
        else:
            raise ValueError(f"Unknown model type: {model_type}")
    
    def train_models(self, X_train, y_train, feature_cols, label_cols):
        """Train models for each scheme"""
        self.feature_cols = feature_cols
        self.label_cols = label_cols
        
        # Create and fit preprocessor
        self.create_preprocessor(X_train)
        X_train_processed = self.preprocessor.transform(X_train)
        
        print(f"Training {self.model_type} models for {len(label_cols)} schemes...")
        
        for scheme in label_cols:
            print(f"\nTraining model for {scheme} - {self.scheme_info.get(scheme, 'Unknown')}...")
            
            # Create and train model
            model = self.get_model()
            model.fit(X_train_processed, y_train[scheme])
            
            # Store model
            self.models[scheme] = model
            
            # Calculate training accuracy
            train_pred = model.predict(X_train_processed)
            train_acc = accuracy_score(y_train[scheme], train_pred)
            print(f"  Training Accuracy: {train_acc:.4f}")
            
            # Cross-validation score (without multiprocessing)
            cv_scores = cross_val_score(model, X_train_processed, y_train[scheme], 
                                       cv=5, scoring='accuracy', n_jobs=1)
            print(f"  Cross-Validation Accuracy: {cv_scores.mean():.4f} (+/- {cv_scores.std():.4f})")
        
        print("\n✓ All models trained successfully!")
        return self.models
    
    def evaluate_models(self, X_test, y_test):
        """Comprehensive evaluation of trained models"""
        if not self.models:
            raise ValueError("No models trained. Call train_models() first.")
        
        X_test_processed = self.preprocessor.transform(X_test)
        
        print("\n" + "="*70)
        print("MODEL EVALUATION RESULTS")
        print("="*70)
        
        for scheme in self.label_cols:
            model = self.models[scheme]
            y_true = y_test[scheme]
            
            # Predictions
            y_pred = model.predict(X_test_processed)
            y_pred_proba = model.predict_proba(X_test_processed)[:, 1]
            
            # Calculate metrics
            accuracy = accuracy_score(y_true, y_pred)
            precision = precision_score(y_true, y_pred, zero_division=0)
            recall = recall_score(y_true, y_pred, zero_division=0)
            f1 = f1_score(y_true, y_pred, zero_division=0)
            
            # ROC-AUC score
            try:
                roc_auc = roc_auc_score(y_true, y_pred_proba)
            except:
                roc_auc = 0.0
            
            # Confusion matrix
            cm = confusion_matrix(y_true, y_pred)
            
            # Store results
            self.evaluation_results[scheme] = {
                'accuracy': accuracy,
                'precision': precision,
                'recall': recall,
                'f1_score': f1,
                'roc_auc': roc_auc,
                'confusion_matrix': cm.tolist(),
                'scheme_name': self.scheme_info.get(scheme, 'Unknown'),
                'total_eligible': int(y_true.sum()),
                'predicted_eligible': int(y_pred.sum())
            }
            
            # Print results
            print(f"\n{scheme} - {self.scheme_info.get(scheme, 'Unknown')}")
            print("-" * 70)
            print(f"  Accuracy:  {accuracy:.4f}")
            print(f"  Precision: {precision:.4f}")
            print(f"  Recall:    {recall:.4f}")
            print(f"  F1-Score:  {f1:.4f}")
            print(f"  ROC-AUC:   {roc_auc:.4f}")
            print(f"  Total Eligible (Actual): {int(y_true.sum())}")
            print(f"  Total Eligible (Predicted): {int(y_pred.sum())}")
            print(f"  Confusion Matrix:\n{cm}")
        
        return self.evaluation_results
    
    def get_feature_importance(self, top_n=10):
        """Get feature importance for tree-based models"""
        if self.model_type not in ['random_forest', 'gradient_boosting']:
            return {}
        
        feature_importance = {}
        feature_names = self._get_feature_names()
        
        for scheme, model in self.models.items():
            if hasattr(model, 'feature_importances_'):
                importances = model.feature_importances_
                indices = np.argsort(importances)[::-1][:top_n]
                
                feature_importance[scheme] = {
                    'features': [feature_names[i] for i in indices],
                    'importance': [float(importances[i]) for i in indices]
                }
        
        return feature_importance
    
    def _get_feature_names(self):
        """Get feature names after preprocessing"""
        cat_features = []
        if hasattr(self.preprocessor.named_transformers_['cat'], 'get_feature_names_out'):
            cat_features = list(self.preprocessor.named_transformers_['cat'].get_feature_names_out())
        
        num_features = ['age', 'income', 'family_size', 'years_experience']
        return cat_features + num_features
    
    def predict(self, X):
        """Predict eligibility for new data"""
        if not self.models:
            raise ValueError("No models trained. Call train_models() first.")
        
        X_processed = self.preprocessor.transform(X)
        predictions = {}
        
        for scheme, model in self.models.items():
            pred = model.predict(X_processed)[0]
            proba = model.predict_proba(X_processed)[0][1] * 100
            
            predictions[scheme] = {
                'eligible': bool(pred),
                'probability': float(proba),
                'scheme_name': self.scheme_info.get(scheme, 'Unknown')
            }
        
        return predictions
    
    def save_models(self, output_dir='models'):
        """Save trained models and preprocessor"""
        import os
        os.makedirs(output_dir, exist_ok=True)
        
        # Save preprocessor
        joblib.dump(self.preprocessor, f'{output_dir}/preprocessor.pkl')
        
        # Save each model
        for scheme, model in self.models.items():
            joblib.dump(model, f'{output_dir}/model_{scheme}.pkl')
        
        # Save metadata
        metadata = {
            'model_type': self.model_type,
            'feature_cols': self.feature_cols,
            'label_cols': self.label_cols,
            'scheme_info': self.scheme_info,
            'evaluation_results': self.evaluation_results
        }
        
        with open(f'{output_dir}/metadata.json', 'w') as f:
            json.dump(metadata, f, indent=4)
        
        print(f"\n✓ Models saved to {output_dir}/")
    
    def load_models(self, input_dir='models'):
        """Load trained models and preprocessor"""
        # Load metadata
        with open(f'{input_dir}/metadata.json', 'r') as f:
            metadata = json.load(f)
        
        self.model_type = metadata['model_type']
        self.feature_cols = metadata['feature_cols']
        self.label_cols = metadata['label_cols']
        self.scheme_info = metadata['scheme_info']
        self.evaluation_results = metadata['evaluation_results']
        
        # Load preprocessor
        self.preprocessor = joblib.load(f'{input_dir}/preprocessor.pkl')
        
        # Load each model
        self.models = {}
        for scheme in self.label_cols:
            self.models[scheme] = joblib.load(f'{input_dir}/model_{scheme}.pkl')
        
        print(f"[OK] Models loaded from {input_dir}/")
    
    def compare_models(self, X_train, y_train, X_test, y_test, model_types=None):
        """Compare different model types"""
        if model_types is None:
            model_types = ['random_forest', 'gradient_boosting', 'logistic_regression']
        
        comparison_results = {}
        
        for model_type in model_types:
            print(f"\n{'='*70}")
            print(f"Training {model_type.upper()} models...")
            print(f"{'='*70}")
            
            trainer = ModelTrainer(model_type=model_type)
            trainer.train_models(X_train, y_train, self.feature_cols, self.label_cols)
            results = trainer.evaluate_models(X_test, y_test)
            
            comparison_results[model_type] = results
        
        return comparison_results


if __name__ == "__main__":
    # Test model training
    from data_generator import DataGenerator
    
    print("Generating data...")
    generator = DataGenerator(n_samples=5000)
    data = generator.generate_data()
    X_train, X_test, y_train, y_test, feature_cols, label_cols = generator.get_train_test_split(data)
    
    print(f"\nTraining set size: {len(X_train)}")
    print(f"Testing set size: {len(X_test)}")
    
    # Train models
    trainer = ModelTrainer(model_type='random_forest')
    trainer.train_models(X_train, y_train, feature_cols, label_cols)
    
    # Evaluate models
    results = trainer.evaluate_models(X_test, y_test)
    
    # Get feature importance
    print("\n" + "="*70)
    print("TOP FEATURE IMPORTANCE")
    print("="*70)
    importance = trainer.get_feature_importance(top_n=5)
    for scheme, imp in importance.items():
        print(f"\n{scheme}:")
        for feat, val in zip(imp['features'], imp['importance']):
            print(f"  {feat}: {val:.4f}")
    
    # Save models
    trainer.save_models()
