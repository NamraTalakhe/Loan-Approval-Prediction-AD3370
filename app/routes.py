
import math

from flask import flash, jsonify, redirect, render_template, request, url_for
import pandas as pd

from . import app
from src.utils import load_model_and_pipeline


# Load model and preprocessing pipeline
model, preprocessor = load_model_and_pipeline()

# Explicit feature list matching the trained preprocessor and dataset schema
FEATURE_COLUMNS = [
    'Gender',
    'Married',
    'Dependents',
    'Education',
    'Self_Employed',
    'ApplicantIncome',
    'CoapplicantIncome',
    'LoanAmount',
    'Loan_Amount_Term',
    'Credit_History',
    'Property_Area',
]

NUMERIC_COLUMNS = [
    'ApplicantIncome',
    'CoapplicantIncome',
    'LoanAmount',
    'Loan_Amount_Term',
    'Credit_History',
]

# Decision threshold
THRESHOLD = 0.5


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/health')
def health():
    return jsonify({'status': 'ok'}), 200


@app.route('/predict', methods=['POST'])
def predict():

    input_data = {}
    errors = []

    # Collect and validate form inputs
    for col in FEATURE_COLUMNS:

        value = request.form.get(col)

        if value is None or value.strip() == '':
            errors.append(f'Missing value for {col}')
            continue

        if col in NUMERIC_COLUMNS:
            try:
                value = float(value)

                if not math.isfinite(value) or value < 0:
                    errors.append(
                        f'{col} must be a valid non-negative number'
                    )
                    continue

            except ValueError:
                errors.append(
                    f'Invalid numeric value for {col}'
                )
                continue

        input_data[col] = value

    if errors:
        for error in errors:
            flash(error, 'danger')

        return redirect(url_for('index'))

    try:

        # Create input DataFrame
        df_input = pd.DataFrame(
            [input_data],
            columns=FEATURE_COLUMNS
        )

        # Apply fitted preprocessing pipeline
        X_processed = preprocessor.transform(df_input)

        # Get approval probability
        probabilities = model.predict_proba(X_processed)[0]

        approved_index = list(model.classes_).index(1)

        approval_probability = float(
            probabilities[approved_index]
        )

        # Apply decision threshold
        prediction = (
            1 if approval_probability >= THRESHOLD else 0
        )

        result = (
            'Approved' if prediction == 1 else 'Rejected'
        )

        probability_percent = (
            approval_probability * 100
        )

        category = (
            'success' if prediction == 1 else 'warning'
        )

        message = (
            f'Prediction Result: {result} | '
            f'Approval Probability: {probability_percent:.2f}% | '
            f'Decision Threshold: {THRESHOLD:.2f}'
        )

        flash(message, category)

    except Exception:

        app.logger.exception(
            'Prediction failed'
        )

        flash(
            'Unable to generate prediction. Please check the input values.',
            'danger'
        )

    return redirect(url_for('index'))
