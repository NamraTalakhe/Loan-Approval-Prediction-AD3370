# Loan Approval Prediction System

## Project Overview

The **Loan Approval Prediction System** is a Python-based project that predicts whether a loan application is likely to be Approved or Rejected based on applicant information.

The system considers various factors such as applicant income, co-applicant income, education, credit history, loan amount and property area to generate a prediction.

This project demonstrates data preparation, model development, performance evaluation, model saving and integration with a Flask web application.

This project is developed for academic purposes. Its predictions are estimates and do not represent actual bank decisions.

## Problem Statement

Banks consider several factors before approving a loan application. These factors include applicant income, credit history, education, loan amount and other personal details.

The objective of this project is to develop a prediction system that analyzes applicant information and estimates the possibility of loan approval.

**Project Details:**
- Project Type: Binary Classification
- Prediction Model: Logistic Regression
- Target Variable: `Loan_Status`
- Output: Approved (Y) or Rejected (N)

## Project Objectives

- Prepare and analyze the loan application dataset.
- Handle missing values and incorrect data.
- Convert categorical information into numerical values.
- Develop a Logistic Regression model.
- Evaluate the model's performance.
- Save and load the model using Joblib.
- Create a web application using Flask.
- Display loan approval predictions based on applicant details.

## Dataset

The project uses a loan application dataset containing **614 records**.

Dataset location:

`data/raw/loan_data.csv`

**Dataset Source:**

https://raw.githubusercontent.com/prasertcbs/basic-dataset/master/Loan-Approval-Prediction.csv

### Download Dataset

Run the following commands in PowerShell:

```powershell
New-Item -ItemType Directory -Force -Path "data\raw"

Invoke-WebRequest `
  -Uri "https://raw.githubusercontent.com/prasertcbs/basic-dataset/master/Loan-Approval-Prediction.csv" `
  -OutFile "data\raw\loan_data.csv"
```

To check whether the dataset exists:

```powershell
Test-Path "data\raw\loan_data.csv"
```

Note: The dataset is not included in the Git repository. Download it separately using the instructions above.

## Input Features

The system uses the following applicant information:

| Feature | Description |
|---|---|
| Gender | Applicant's gender |
| Married | Marital status |
| Dependents | Number of dependents |
| Education | Education qualification |
| Self_Employed | Employment status |
| ApplicantIncome | Applicant's income |
| CoapplicantIncome | Co-applicant's income |
| LoanAmount | Requested loan amount |
| Loan_Amount_Term | Loan repayment period |
| Credit_History | Credit history |
| Property_Area | Property location |

**Target Variable:** `Loan_Status`

- Y – Approved
- N – Rejected

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data handling and processing |
| NumPy | Numerical operations |
| Scikit-learn | Data preprocessing and model development |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Joblib | Saving and loading model files |
| Flask | Web application development |
| HTML | Web page structure |
| CSS | Web page styling |

## Project Workflow

1. **Problem Definition:** Identify the loan approval prediction problem.
2. **Data Collection:** Load the loan application dataset.
3. **Data Preparation:** Handle missing values and prepare the dataset.
4. **Data Preprocessing:** Apply One-Hot Encoding and Standard Scaling.
5. **Data Splitting:** Divide the dataset into training and testing sets.
6. **Model Development:** Train a Logistic Regression model.
7. **Model Evaluation:** Evaluate the results using accuracy, precision, recall, F1-score and ROC-AUC.
8. **Model Saving:** Save the model and preprocessing object using Joblib.
9. **Web Application:** Integrate the saved files into a Flask application.
10. **Prediction:** Display the predicted loan status and estimated approval probability.

## Model Performance

The model was evaluated using 123 test records.

| Evaluation Metric | Result |
|---|---:|
| Accuracy | 86.18% |
| Precision | 84.00% |
| Recall | 98.82% |
| F1-Score | 90.81% |
| Specificity | 57.89% |
| ROC-AUC | 85.23% |

### Confusion Matrix

```text
[[22 16]
 [ 1 84]]
```

| Actual / Predicted | Rejected | Approved |
|---|---:|---:|
| Rejected | 22 | 16 |
| Approved | 1 | 84 |

### Model Evaluation

- **Accuracy:** Measures the overall percentage of correct predictions.
- **Precision:** Measures how many predicted approvals were actually approved.
- **Recall:** Measures how many actual approvals were correctly identified.
- **F1-Score:** Represents the balance between precision and recall.
- **Specificity:** Measures how many actual rejections were correctly identified.
- **ROC-AUC:** Measures the ability to distinguish between approved and rejected applications.

## Saved Model Files

The trained model and preprocessing object are saved using Joblib.

```text
model.joblib
preprocessor.joblib
```

- `model.joblib` – Stores the trained Logistic Regression model.
- `preprocessor.joblib` – Stores the preprocessing object.

## Web Application

The project uses Flask to provide an interactive web interface.

Users can enter applicant details through a web form and receive a predicted loan approval result.

**Application Features:**
- Applicant information input form.
- Income and loan amount details.
- Credit history information.
- Loan approval prediction.
- Estimated approval probability.
- Simple and user-friendly interface.

### Run the Application

Execute the following command:

```powershell
python -m flask --app app run --debug
```

Open the following URL in your browser:

http://127.0.0.1:5000

Press `Ctrl + C` in the terminal to stop the application.

## Installation and Setup

### Prerequisites

- Python
- Git
- Internet connection

### 1. Clone the Repository

```bash
git clone https://github.com/NamraTalakhe/Loan-Approval-Prediction-AD3370.git
```

### 2. Navigate to the Project Folder

```bash
cd Loan-Approval-Prediction-AD3370
```

### 3. Create a Virtual Environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 4. Install Required Libraries

```bash
python -m pip install -r requirements.txt
```

### 5. Download the Dataset

Follow the dataset download instructions provided above.

### 6. Verify the Project

```bash
python verify_all.py
```

### 7. Run the Web Application

```bash
python -m flask --app app run --debug
```

Visit http://127.0.0.1:5000 to access the application.

## Project Folder Structure

```text
Loan-Approval-Prediction-AD3370/
│
├── .github/
├── app/
├── notebooks/
├── outputs/
├── src/
├── model.joblib
├── preprocessor.joblib
├── requirements.txt
├── verify_all.py
└── README.md
```

The dataset folder is created separately during setup:

```text
data/
└── raw/
    └── loan_data.csv
```

## Future Enhancements

- Improve prediction performance.
- Add user registration and login.
- Store applicant information in a database.
- Generate downloadable prediction reports.
- Improve the web application interface.
- Deploy the application online.

## Author

**Namrata Lakhe**

B.Tech – Artificial Intelligence and Data Science

## Disclaimer

This project is developed for educational purposes only. The predictions are based on the available dataset and should not be considered actual financial or banking decisions.
## Limitations and Future Scope

### Current limitations

-   The dataset contains 614 records, which is relatively small.
-   The target classes are imbalanced.
-   The model may reflect patterns or biases present in the historical
    dataset.
-   Logistic Regression may not capture complex non-linear
    relationships.
-   The reported specificity indicates that some rejected applications
    are incorrectly classified as approved.
-   The Flask application is a local academic demonstration, not a
    production lending service.
-   Model predictions are estimates and must not be treated as actual
    financial decisions.

### Future enhancements

-   Compare Logistic Regression with Decision Tree, Random Forest, and
    Support Vector Machine models.
-   Use cross-validation and systematic hyperparameter tuning.
-   Evaluate class imbalance and threshold selection using validation
    data.
-   Add more robust input validation and automated tests.
-   Improve the interface with model-performance visualisations.
-   Add privacy-conscious prediction history if required.
-   Deploy the application in a controlled environment after security,
    fairness, and reliability reviews.


## References

-   Dataset source:
    https://raw.githubusercontent.com/prasertcbs/basic-dataset/master/Loan-Approval-Prediction.csv
-   Scikit-learn documentation: https://scikit-learn.org/
-   Flask documentation: https://flask.palletsprojects.com/
-   Pandas documentation: https://pandas.pydata.org/
-   NumPy documentation: https://numpy.org/
-   Joblib documentation: https://joblib.readthedocs.io/

------------------------------------------------------------------------

**Academic Project:** Machine Learning -- Unit VI: End-to-End Machine
Learning Project\
**Repository:**
https://github.com/NamraTalakhe/Loan-Approval-Prediction-AD3370

