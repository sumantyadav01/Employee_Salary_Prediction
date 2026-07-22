import pandas as pd


def prepare_input(input_df, encoders, feature_columns):
    """
    Encode categorical columns and arrange features
    exactly as used during model training.
    """

    input_df = input_df.copy()

    # Encode categorical columns
    for column, encoder in encoders.items():
        if column in input_df.columns:
            input_df[column] = encoder.transform(input_df[column])

    # Arrange feature order
    input_df = input_df.reindex(columns=feature_columns)

    return input_df


def predict_salary(model, input_df):
    """
    Predict salary using trained model.
    """

    prediction = model.predict(input_df)

    return prediction[0]