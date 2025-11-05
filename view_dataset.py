"""
Dataset Viewer and Exporter
View dataset statistics and export sample data to CSV
"""

from data_generator import DataGenerator
import pandas as pd
import json

print("\n" + "="*70)
print("AIML PROJECT - DATASET INFORMATION")
print("="*70 + "\n")

# Generate dataset
print("📊 Generating dataset...")
generator = DataGenerator(n_samples=5000, random_state=42)
data = generator.generate_data()

print(f"✓ Dataset generated with {len(data)} samples\n")

# Display basic information
print("="*70)
print("DATASET OVERVIEW")
print("="*70)
print(f"\nTotal Samples: {len(data)}")
print(f"Total Features: {len(data.columns)}")
print(f"Features: {', '.join(data.columns.tolist())}\n")

# Show first few rows
print("="*70)
print("SAMPLE DATA (First 10 rows)")
print("="*70)
print(data.head(10).to_string())

# Show data types
print("\n" + "="*70)
print("DATA TYPES")
print("="*70)
print(data.dtypes)

# Show statistics
print("\n" + "="*70)
print("STATISTICAL SUMMARY")
print("="*70)
print(data.describe())

# Show categorical distributions
print("\n" + "="*70)
print("CATEGORICAL FEATURE DISTRIBUTIONS")
print("="*70)

print("\n📍 Occupation Distribution:")
print(data['occupation'].value_counts().to_string())

print("\n👥 Category Distribution:")
print(data['category'].value_counts().to_string())

print("\n🌍 Location Distribution:")
print(data['location'].value_counts().to_string())

print("\n🎓 Education Distribution:")
print(data['education'].value_counts().to_string())

# Show scheme eligibility counts
print("\n" + "="*70)
print("SCHEME ELIGIBILITY COUNTS")
print("="*70)
scheme_cols = [col for col in data.columns if col.startswith('S')]
for scheme in scheme_cols:
    count = data[scheme].sum()
    percentage = (count / len(data)) * 100
    print(f"{scheme}: {count:4d} eligible ({percentage:5.2f}%)")

# Get detailed statistics
print("\n" + "="*70)
print("DETAILED STATISTICS")
print("="*70)
stats = generator.get_feature_statistics(data)
print(f"\nAge Statistics:")
print(f"  Mean: {stats['age_stats']['mean']:.2f} years")
print(f"  Median: {stats['age_stats']['median']:.2f} years")
print(f"  Std Dev: {stats['age_stats']['std']:.2f} years")

print(f"\nIncome Statistics:")
print(f"  Mean: ₹{stats['income_stats']['mean']:,.2f}")
print(f"  Median: ₹{stats['income_stats']['median']:,.2f}")
print(f"  Std Dev: ₹{stats['income_stats']['std']:,.2f}")

# Export to CSV
print("\n" + "="*70)
print("EXPORTING DATASET")
print("="*70)

# Full dataset
csv_file = "dataset_full.csv"
data.to_csv(csv_file, index=False)
print(f"✓ Full dataset saved to: {csv_file}")

# Sample dataset (100 rows)
sample_file = "dataset_sample.csv"
data.head(100).to_csv(sample_file, index=False)
print(f"✓ Sample dataset (100 rows) saved to: {sample_file}")

# Eligible users only
eligible_file = "dataset_eligible_users.csv"
eligible_data = data[data[scheme_cols].sum(axis=1) > 0]
eligible_data.to_csv(eligible_file, index=False)
print(f"✓ Eligible users dataset ({len(eligible_data)} rows) saved to: {eligible_file}")

# Summary statistics
stats_file = "dataset_statistics.json"
with open(stats_file, 'w') as f:
    json.dump(stats, f, indent=4)
print(f"✓ Statistics saved to: {stats_file}")

print("\n" + "="*70)
print("✓ DATASET INFORMATION COMPLETE")
print("="*70)
print("\n📁 Files Created:")
print(f"  1. {csv_file} - Full dataset (5000 rows)")
print(f"  2. {sample_file} - Sample data (100 rows)")
print(f"  3. {eligible_file} - Users with at least one eligible scheme")
print(f"  4. {stats_file} - Statistical summary in JSON format")
print("\n💡 You can open these CSV files in Excel or any spreadsheet application")
print("="*70 + "\n")
