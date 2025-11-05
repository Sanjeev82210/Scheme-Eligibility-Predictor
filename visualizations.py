"""
Advanced Visualization Module
Creates comprehensive visualizations for data analysis and model evaluation
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix, roc_curve, auc
import os
import warnings
warnings.filterwarnings('ignore')

# Set style
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")


class Visualizer:
    """Create comprehensive visualizations for AIML project"""
    
    def __init__(self, output_dir='static/plots'):
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)
        
        # Color schemes
        self.colors = {
            'primary': '#3498db',
            'secondary': '#2ecc71',
            'accent': '#e74c3c',
            'warning': '#f39c12',
            'info': '#9b59b6'
        }
        
    def create_all_visualizations(self, data, evaluation_results=None, 
                                  feature_importance=None, X_test=None, 
                                  y_test=None, models=None, preprocessor=None):
        """Create all visualizations"""
        print("Creating visualizations...")
        
        # Data distribution plots
        self.plot_age_distribution(data)
        self.plot_income_distribution(data)
        self.plot_occupation_distribution(data)
        self.plot_category_distribution(data)
        self.plot_location_distribution(data)
        self.plot_education_distribution(data)
        
        # Advanced plots
        self.plot_age_income_scatter(data)
        self.plot_correlation_heatmap(data)
        self.plot_scheme_eligibility(data)
        self.plot_occupation_income_boxplot(data)
        self.plot_age_groups_analysis(data)
        
        # Model evaluation plots
        if evaluation_results:
            self.plot_model_performance_comparison(evaluation_results)
            self.plot_confusion_matrices(evaluation_results)
        
        # Feature importance
        if feature_importance:
            self.plot_feature_importance(feature_importance)
        
        # ROC curves
        if X_test is not None and y_test is not None and models and preprocessor:
            self.plot_roc_curves(X_test, y_test, models, preprocessor)
        
        print(f"✓ All visualizations saved to {self.output_dir}/")
    
    def plot_age_distribution(self, data):
        """Plot age distribution with statistical annotations"""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        sns.histplot(data['age'], bins=30, kde=True, color=self.colors['primary'], 
                    edgecolor='black', alpha=0.7, ax=ax)
        
        # Add mean and median lines
        mean_age = data['age'].mean()
        median_age = data['age'].median()
        
        ax.axvline(mean_age, color='red', linestyle='--', linewidth=2, 
                   label=f'Mean: {mean_age:.1f}')
        ax.axvline(median_age, color='green', linestyle='--', linewidth=2, 
                   label=f'Median: {median_age:.1f}')
        
        ax.set_title('Age Distribution of Citizens', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Age (years)', fontsize=12)
        ax.set_ylabel('Frequency', fontsize=12)
        ax.legend(fontsize=10)
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/age_distribution.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def plot_income_distribution(self, data):
        """Plot income distribution"""
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        
        # Linear scale
        sns.histplot(data['income'], bins=40, kde=True, color=self.colors['secondary'], 
                    edgecolor='black', alpha=0.7, ax=ax1)
        ax1.set_title('Income Distribution (Linear Scale)', fontsize=14, fontweight='bold')
        ax1.set_xlabel('Income (₹)', fontsize=11)
        ax1.set_ylabel('Frequency', fontsize=11)
        ax1.grid(True, alpha=0.3)
        
        # Log scale
        sns.histplot(data['income'], bins=40, kde=True, color=self.colors['warning'], 
                    edgecolor='black', alpha=0.7, ax=ax2)
        ax2.set_yscale('log')
        ax2.set_title('Income Distribution (Log Scale)', fontsize=14, fontweight='bold')
        ax2.set_xlabel('Income (₹)', fontsize=11)
        ax2.set_ylabel('Frequency (log scale)', fontsize=11)
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/income_distribution.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def plot_occupation_distribution(self, data):
        """Plot occupation distribution"""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        occupation_counts = data['occupation'].value_counts()
        colors_list = sns.color_palette('Set2', len(occupation_counts))
        
        bars = ax.barh(occupation_counts.index, occupation_counts.values, color=colors_list, 
                      edgecolor='black', alpha=0.8)
        
        # Add value labels
        for i, bar in enumerate(bars):
            width = bar.get_width()
            ax.text(width + 20, bar.get_y() + bar.get_height()/2, 
                   f'{int(width)}', ha='left', va='center', fontsize=10, fontweight='bold')
        
        ax.set_title('Occupation Distribution', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Count', fontsize=12)
        ax.set_ylabel('Occupation', fontsize=12)
        ax.grid(True, alpha=0.3, axis='x')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/occupation_distribution.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def plot_category_distribution(self, data):
        """Plot category distribution as pie chart"""
        fig, ax = plt.subplots(figsize=(10, 7))
        
        category_counts = data['category'].value_counts()
        colors_list = sns.color_palette('pastel', len(category_counts))
        
        wedges, texts, autotexts = ax.pie(category_counts.values, labels=category_counts.index, 
                                          autopct='%1.1f%%', startangle=90, colors=colors_list,
                                          explode=[0.05] * len(category_counts),
                                          shadow=True, textprops={'fontsize': 11, 'fontweight': 'bold'})
        
        ax.set_title('Category Distribution', fontsize=16, fontweight='bold', pad=20)
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/category_distribution.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def plot_location_distribution(self, data):
        """Plot location distribution"""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        location_counts = data['location'].value_counts()
        colors_list = sns.color_palette('coolwarm', len(location_counts))
        
        bars = ax.bar(location_counts.index, location_counts.values, color=colors_list, 
                     edgecolor='black', alpha=0.8, linewidth=1.5)
        
        # Add value labels on top of bars
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{int(height)}', ha='center', va='bottom', fontsize=10, fontweight='bold')
        
        ax.set_title('Location Distribution', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('State', fontsize=12)
        ax.set_ylabel('Count', fontsize=12)
        ax.grid(True, alpha=0.3, axis='y')
        plt.xticks(rotation=45, ha='right')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/location_distribution.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def plot_education_distribution(self, data):
        """Plot education level distribution"""
        fig, ax = plt.subplots(figsize=(10, 6))
        
        education_counts = data['education'].value_counts()
        education_order = ['Primary', 'High School', 'Undergraduate', 'Graduate', 'Postgraduate']
        education_counts = education_counts.reindex([e for e in education_order if e in education_counts.index])
        
        colors_list = sns.color_palette('viridis', len(education_counts))
        bars = ax.bar(education_counts.index, education_counts.values, color=colors_list, 
                     edgecolor='black', alpha=0.8, linewidth=1.5)
        
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{int(height)}', ha='center', va='bottom', fontsize=10, fontweight='bold')
        
        ax.set_title('Education Level Distribution', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Education Level', fontsize=12)
        ax.set_ylabel('Count', fontsize=12)
        ax.grid(True, alpha=0.3, axis='y')
        plt.xticks(rotation=30, ha='right')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/education_distribution.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def plot_age_income_scatter(self, data):
        """Scatter plot of age vs income with occupation colors"""
        fig, ax = plt.subplots(figsize=(12, 7))
        
        occupations = data['occupation'].unique()
        colors_map = dict(zip(occupations, sns.color_palette('tab10', len(occupations))))
        
        for occ in occupations:
            subset = data[data['occupation'] == occ]
            ax.scatter(subset['age'], subset['income'], label=occ, 
                      color=colors_map[occ], alpha=0.6, s=50, edgecolor='black', linewidth=0.5)
        
        ax.set_title('Age vs Income by Occupation', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Age (years)', fontsize=12)
        ax.set_ylabel('Income (₹)', fontsize=12)
        ax.legend(title='Occupation', bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=9)
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/age_income_scatter.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def plot_correlation_heatmap(self, data):
        """Plot correlation heatmap of numerical features"""
        fig, ax = plt.subplots(figsize=(12, 10))
        
        # Select numerical columns including scheme labels
        numerical_cols = ['age', 'income', 'family_size', 'years_experience',
                         'S001', 'S002', 'S003', 'S004', 'S005', 'S006', 'S007']
        corr_data = data[numerical_cols].corr()
        
        sns.heatmap(corr_data, annot=True, fmt='.2f', cmap='coolwarm', center=0,
                   square=True, linewidths=1, cbar_kws={"shrink": 0.8}, ax=ax,
                   vmin=-1, vmax=1)
        
        ax.set_title('Feature Correlation Heatmap', fontsize=16, fontweight='bold', pad=20)
        plt.xticks(rotation=45, ha='right')
        plt.yticks(rotation=0)
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/correlation_heatmap.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def plot_scheme_eligibility(self, data):
        """Plot scheme eligibility counts"""
        fig, ax = plt.subplots(figsize=(12, 7))
        
        scheme_cols = [col for col in data.columns if col.startswith('S')]
        eligibility_counts = data[scheme_cols].sum().sort_values(ascending=True)
        
        scheme_names = {
            'S001': 'PM-KISAN',
            'S002': 'Student Scholarship',
            'S003': 'Women Entrepreneurship',
            'S004': 'Senior Citizen Pension',
            'S005': 'Telangana Skill Mission',
            'S006': 'SC/ST Welfare',
            'S007': 'MSME Support'
        }
        
        labels = [f"{scheme}\n{scheme_names.get(scheme, '')}" for scheme in eligibility_counts.index]
        colors_list = sns.color_palette('Spectral', len(eligibility_counts))
        
        bars = ax.barh(labels, eligibility_counts.values, color=colors_list, 
                      edgecolor='black', alpha=0.8, linewidth=1.5)
        
        # Add value labels
        for i, bar in enumerate(bars):
            width = bar.get_width()
            percentage = (width / len(data)) * 100
            ax.text(width + 30, bar.get_y() + bar.get_height()/2, 
                   f'{int(width)} ({percentage:.1f}%)', 
                   ha='left', va='center', fontsize=10, fontweight='bold')
        
        ax.set_title('Scheme Eligibility Statistics', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Number of Eligible Citizens', fontsize=12)
        ax.set_ylabel('Scheme', fontsize=12)
        ax.grid(True, alpha=0.3, axis='x')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/scheme_eligibility.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def plot_occupation_income_boxplot(self, data):
        """Box plot of income by occupation"""
        fig, ax = plt.subplots(figsize=(12, 7))
        
        occupation_order = data.groupby('occupation')['income'].median().sort_values().index
        
        sns.boxplot(data=data, y='occupation', x='income', order=occupation_order,
                   palette='Set3', ax=ax, linewidth=1.5)
        
        ax.set_title('Income Distribution by Occupation', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Income (₹)', fontsize=12)
        ax.set_ylabel('Occupation', fontsize=12)
        ax.grid(True, alpha=0.3, axis='x')
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/occupation_income_boxplot.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def plot_age_groups_analysis(self, data):
        """Analyze eligibility by age groups"""
        fig, ax = plt.subplots(figsize=(12, 7))
        
        # Create age groups
        data_copy = data.copy()
        data_copy['age_group'] = pd.cut(data_copy['age'], 
                                        bins=[0, 18, 25, 35, 50, 60, 100],
                                        labels=['0-18', '18-25', '25-35', '35-50', '50-60', '60+'])
        
        scheme_cols = [col for col in data.columns if col.startswith('S')]
        age_scheme_data = data_copy.groupby('age_group')[scheme_cols].sum()
        
        age_scheme_data.plot(kind='bar', ax=ax, width=0.8, edgecolor='black', linewidth=1.5)
        
        ax.set_title('Scheme Eligibility by Age Group', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Age Group', fontsize=12)
        ax.set_ylabel('Number of Eligible Citizens', fontsize=12)
        ax.legend(title='Schemes', bbox_to_anchor=(1.05, 1), loc='upper left')
        ax.grid(True, alpha=0.3, axis='y')
        plt.xticks(rotation=0)
        
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/age_groups_analysis.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def plot_model_performance_comparison(self, evaluation_results):
        """Compare model performance metrics"""
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        
        schemes = list(evaluation_results.keys())
        metrics = ['accuracy', 'precision', 'recall', 'f1_score']
        metric_names = ['Accuracy', 'Precision', 'Recall', 'F1-Score']
        
        for idx, (metric, metric_name) in enumerate(zip(metrics, metric_names)):
            ax = axes[idx // 2, idx % 2]
            values = [evaluation_results[scheme][metric] for scheme in schemes]
            
            bars = ax.bar(schemes, values, color=sns.color_palette('husl', len(schemes)),
                         edgecolor='black', alpha=0.8, linewidth=1.5)
            
            # Add value labels
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'{height:.3f}', ha='center', va='bottom', fontsize=9, fontweight='bold')
            
            ax.set_title(f'{metric_name} by Scheme', fontsize=13, fontweight='bold')
            ax.set_xlabel('Scheme', fontsize=11)
            ax.set_ylabel(metric_name, fontsize=11)
            ax.set_ylim([0, 1.1])
            ax.grid(True, alpha=0.3, axis='y')
            plt.setp(ax.xaxis.get_majorticklabels(), rotation=45, ha='right')
        
        plt.suptitle('Model Performance Comparison', fontsize=16, fontweight='bold', y=1.00)
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/model_performance.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def plot_confusion_matrices(self, evaluation_results):
        """Plot confusion matrices for all schemes"""
        n_schemes = len(evaluation_results)
        n_cols = 3
        n_rows = (n_schemes + n_cols - 1) // n_cols
        
        fig, axes = plt.subplots(n_rows, n_cols, figsize=(15, 5*n_rows))
        axes = axes.flatten() if n_schemes > 1 else [axes]
        
        for idx, (scheme, results) in enumerate(evaluation_results.items()):
            cm = np.array(results['confusion_matrix'])
            
            sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', cbar=True,
                       xticklabels=['Not Eligible', 'Eligible'],
                       yticklabels=['Not Eligible', 'Eligible'],
                       ax=axes[idx], linewidths=2, linecolor='black')
            
            axes[idx].set_title(f"{scheme}\n{results['scheme_name']}", 
                              fontsize=12, fontweight='bold')
            axes[idx].set_xlabel('Predicted', fontsize=10)
            axes[idx].set_ylabel('Actual', fontsize=10)
        
        # Hide unused subplots
        for idx in range(n_schemes, len(axes)):
            axes[idx].axis('off')
        
        plt.suptitle('Confusion Matrices for All Schemes', fontsize=16, fontweight='bold', y=1.00)
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/confusion_matrices.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def plot_feature_importance(self, feature_importance):
        """Plot feature importance for all schemes"""
        n_schemes = len(feature_importance)
        n_cols = 2
        n_rows = (n_schemes + n_cols - 1) // n_cols
        
        fig, axes = plt.subplots(n_rows, n_cols, figsize=(14, 5*n_rows))
        axes = axes.flatten() if n_schemes > 1 else [axes]
        
        for idx, (scheme, imp_data) in enumerate(feature_importance.items()):
            features = imp_data['features']
            importance = imp_data['importance']
            
            colors_list = sns.color_palette('rocket', len(features))
            bars = axes[idx].barh(features, importance, color=colors_list, 
                                 edgecolor='black', alpha=0.8, linewidth=1.5)
            
            # Add value labels
            for bar in bars:
                width = bar.get_width()
                axes[idx].text(width, bar.get_y() + bar.get_height()/2,
                             f'{width:.4f}', ha='left', va='center', 
                             fontsize=9, fontweight='bold')
            
            axes[idx].set_title(f'{scheme} - Top Features', fontsize=12, fontweight='bold')
            axes[idx].set_xlabel('Importance', fontsize=10)
            axes[idx].grid(True, alpha=0.3, axis='x')
        
        # Hide unused subplots
        for idx in range(n_schemes, len(axes)):
            axes[idx].axis('off')
        
        plt.suptitle('Feature Importance Analysis', fontsize=16, fontweight='bold', y=1.00)
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/feature_importance.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def plot_roc_curves(self, X_test, y_test, models, preprocessor):
        """Plot ROC curves for all schemes"""
        X_test_processed = preprocessor.transform(X_test)
        
        n_schemes = len(models)
        n_cols = 3
        n_rows = (n_schemes + n_cols - 1) // n_cols
        
        fig, axes = plt.subplots(n_rows, n_cols, figsize=(15, 5*n_rows))
        axes = axes.flatten() if n_schemes > 1 else [axes]
        
        for idx, (scheme, model) in enumerate(models.items()):
            y_true = y_test[scheme]
            y_pred_proba = model.predict_proba(X_test_processed)[:, 1]
            
            fpr, tpr, _ = roc_curve(y_true, y_pred_proba)
            roc_auc = auc(fpr, tpr)
            
            axes[idx].plot(fpr, tpr, color='darkorange', lw=2, 
                          label=f'ROC curve (AUC = {roc_auc:.3f})')
            axes[idx].plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--', 
                          label='Random Classifier')
            
            axes[idx].set_xlim([0.0, 1.0])
            axes[idx].set_ylim([0.0, 1.05])
            axes[idx].set_xlabel('False Positive Rate', fontsize=10)
            axes[idx].set_ylabel('True Positive Rate', fontsize=10)
            axes[idx].set_title(f'{scheme} - ROC Curve', fontsize=12, fontweight='bold')
            axes[idx].legend(loc="lower right", fontsize=9)
            axes[idx].grid(True, alpha=0.3)
        
        # Hide unused subplots
        for idx in range(n_schemes, len(axes)):
            axes[idx].axis('off')
        
        plt.suptitle('ROC Curves for All Schemes', fontsize=16, fontweight='bold', y=1.00)
        plt.tight_layout()
        plt.savefig(f'{self.output_dir}/roc_curves.png', dpi=300, bbox_inches='tight')
        plt.close()


if __name__ == "__main__":
    # Test visualizations
    from data_generator import DataGenerator
    
    print("Generating data...")
    generator = DataGenerator(n_samples=5000)
    data = generator.generate_data()
    
    print("Creating visualizations...")
    visualizer = Visualizer()
    visualizer.create_all_visualizations(data)
    
    print("✓ Test visualizations created successfully!")
