# Task 2: Housing Price Prediction

## Project Overview
This project predicts median house values using the California Housing Dataset and Machine Learning regression algorithms.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn

## Machine Learning Models
1. Linear Regression
2. Ridge Regression
3. Lasso Regression

## Dataset
California Housing Dataset containing 20,640 records and 8 input features.

## Evaluation Metrics
- Root Mean Squared Error (RMSE)
- Mean Absolute Error (MAE)
- R² Score

## Results

| Model | RMSE | MAE | R² Score |
|---|---:|---:|---:|
| Linear Regression | 0.7456 | 0.5332 | 0.5758 |
| Ridge Regression | 0.7456 | 0.5332 | 0.5758 |
| Lasso Regression | 0.7446 | 0.5331 | 0.5769 |

**Best Model:** Lasso Regression

## How to Run

Install the required libraries:

```bash
python -m pip install pandas numpy matplotlib seaborn scikit-learn
```

Run the program:

```bash
python housing_price_prediction.py
```

## Output
The program displays model evaluation results and generates `model_comparison.png`.

## Learning Outcomes
- Loading and exploring datasets
- Handling missing values
- Splitting data into training and testing sets
- Building regression models
- Evaluating machine learning performance
- Comparing different regression algorithms