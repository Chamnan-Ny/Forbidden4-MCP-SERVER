# Model Data Preparation & Evaluation

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-463190111806AE7E`
> Repository: HackTricks-wiki/hacktricks
> Original path: src/AI/AI-Model-Data-Preparation-and-Evaluation.md
> Source: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-Model-Data-Preparation-and-Evaluation.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** Unknown
**Difficulty:** 

## Description

Data collection involves gathering data from various sources, which can include: Databases: Extracting data from relational databases (e.g., SQL databases) or NoSQL databases (e.g., MongoDB). APIs: Fetching data from web APIs, which can provide real-time or historical data. Files: Reading data from files in formats like CSV, JSON, or XML. Web Scraping: Collecting data from websites using web scraping techniques. Depending on the goal of the machine learning project, the data will be extracted and collected from relevant sources to ensure it is representative of the problem domain.

## Concept

Data collection involves gathering data from various sources, which can include: Databases: Extracting data from relational databases (e.g., SQL databases) or NoSQL databases (e.g., MongoDB). APIs: Fetching data from web APIs, which can provide real-time or historical data. Files: Reading data from files in formats like CSV, JSON, or XML. Web Scraping: Collecting data from websites using web scraping techniques. Depending on the goal of the machine learning project, the data will be extracted and collected from relevant sources to ensure it is representative of the problem domain.

## Objective

Reproduce the documented solution for Model Data Preparation & Evaluation and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Example of data cleaning
- Accuracy
- Precision
- Recall (Sensitivity)

## Tools

python, strings

## Phases

### analysis: Example of data cleaning

Perform the documented Example of data cleaning step.

```python
import re

import numpy as np
import pandas as pd
from sklearn.impute import KNNImputer, SimpleImputer

# Load the dataset
df = pd.read_csv('data.csv')

# Finding invalid values based on a specific function
def is_valid_positive_int(num):
    try:
        num = int(num)
        return 1 <= num <= 31
    except ValueError:
        return False

invalid_days = df[~df['days'].astype(str).apply(is_valid_positive_int)]

## Dropping rows with invalid days
df = df.drop(invalid_days.index, errors='ignore')

# Set "NaN" values to a specific value
## For example, setting NaN values in the 'days' column to 0
df['days'] = pd.to_numeric(df['days'], errors='coerce')

## For example, set "NaN" to not ips
def is_valid_ip(ip):
    pattern = re.compile(r'^((25[0-5]|2[0-4][0-9]|[01]?\d?\d)\.){3}(25[0-5]|2[0-4]\d|[01]?\d?\d)$')
    if pd.isna(ip) or not pattern.match(str(ip)):
        return np.nan
    return ip
df['ip'] = df['ip'].apply(is_valid_ip)

# Filling missing values based on different strategies
numeric_cols = ["days", "hours", "minutes"]
categorical_cols = ["ip", "status"]

## Filling missing values in numeric columns with the median
num_imputer = SimpleImputer(strategy='median')
df[numeric_cols] = num_imputer.fit_transform(df[numeric_cols])

## Filling missing values in categorical columns with the most frequent value
cat_imputer = SimpleImputer(strategy='most_frequent')
df[categorical_cols] = cat_imputer.fit_transform(df[categorical_cols])

## Filling missing values in numeric columns using KNN imputation
knn_imputer = KNNImputer(n_neighbors=5)
df[numeric_cols] = knn_imputer.fit_transform(df[numeric_cols])

# Filling missing values
df.fillna(df.mean(numeric_only=True), inplace=True)

# Removing duplicates
df.drop_duplicates(inplace=True)
# Filtering outliers using Z-score
from scipy import stats
z_scores = np.abs(stats.zscore(df.select_dtypes(include=['float64', 'int64']), nan_policy='omit'))
df = df[(z_scores < 3).all(axis=1)]
```

### analysis: Accuracy

Accuracy is the proportion of correctly predicted instances out of the total instances. It is calculated as: [!TIP] Accuracy is a simple and intuitive metric, but it may not be suitable for imbalanced datasets where one class dominates the others as it can give a misleading impression of model performance. For example, if 90% of the data belongs to class A and the model predicts all instances as class A, it will achieve 90% accuracy, but it won't be useful for predicting class B.

Documented artifact:
Accuracy = (Number of Correct Predictions) / (Total Number of Predictions)

### analysis: Precision

Precision is the proportion of true positive predictions out of all positive predictions made by the model. It is calculated as: [!TIP] Precision is particularly important in scenarios where false positives are costly or undesirable, such as in medical diagnoses or fraud detection. For example, if a model predicts 100 instances as positive, but only 80 of them are actually positive, the precision would be 0.8 (80%).

Documented artifact:
Precision = (True Positives) / (True Positives + False Positives)

### analysis: Recall (Sensitivity)

Recall, also known as sensitivity or true positive rate, is the proportion of true positive predictions out of all actual positive instances. It is calculated as: [!TIP] Recall is crucial in scenarios where false negatives are costly or undesirable, such as in disease detection or spam filtering. For example, if a model identifies 80 out of 100 actual positive instances, the recall would be 0.8 (80%).

Documented artifact:
Recall = (True Positives) / (True Positives + False Negatives)

### analysis: F1 Score

The F1 score is the harmonic mean of precision and recall, providing a balance between the two metrics. It is calculated as: [!TIP] The F1 score is particularly useful when dealing with imbalanced datasets, as it considers both false positives and false negatives. It provides a single metric that captures the trade-off between precision and recall. For example, if a model has a precision of 0.8 and a recall of 0.6, the F1 score would be approximately 0.69.

Documented artifact:
F1 Score = 2 * (Precision * Recall) / (Precision + Recall)

### analysis: Specificity

Specificity, also known as true negative rate, is the proportion of true negative predictions out of all actual negative instances. It is calculated as: [!TIP] Specificity is important in scenarios where false positives are costly or undesirable, such as in medical testing or fraud detection. It helps assess how well the model identifies negative instances. For example, if a model correctly identifies 90 out of 100 actual negative instances, the specificity would be 0.9 (90%).

Documented artifact:
Specificity = (True Negatives) / (True Negatives + False Positives)

### analysis: Matthews Correlation Coefficient (MCC)

The Matthews Correlation Coefficient (MCC) is a measure of the quality of binary classifications. It takes into account true and false positives and negatives, providing a balanced view of the model's performance. The MCC is calculated as: TP: True Positives TN: True Negatives FP: False Positives FN: False Negatives [!TIP] The MCC ranges from -1 to 1, where 1 indicates perfect classification, 0 indicates random guessing, and -1 indicates total disagreement between prediction and observation. It

Documented artifact:
MCC = (TP * TN - FP * FN) / sqrt((TP + FP) * (TP + FN) * (TN + FP) * (TN + FN))

### analysis: Mean Absolute Error (MAE)

Mean Absolute Error (MAE) is a regression metric that measures the average absolute difference between predicted and actual values. It is calculated as: n: Number of instances y_i: Actual value for instance i ŷ_i: Predicted value for instance i [!TIP] MAE provides a straightforward interpretation of the average error in predictions, making it easy to understand. It is less sensitive to outliers compared to other metrics like Mean Squared Error (MSE). For example, if a model has an MAE of 5, it m

Documented artifact:
MAE = (1/n) * Σ|y_i - ŷ_i|

## Source

- Repository: `HackTricks-wiki/hacktricks`
- Path: `src/AI/AI-Model-Data-Preparation-and-Evaluation.md`
- Commit: `fa80fac5c88b43a9f461fcf47f4fe5962178e48e`
- URL: https://github.com/HackTricks-wiki/hacktricks/blob/fa80fac5c88b43a9f461fcf47f4fe5962178e48e/src/AI/AI-Model-Data-Preparation-and-Evaluation.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
