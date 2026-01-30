import pickle

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

from app.consts import MODEL_PATH

if __name__ == '__main__':

    # Generate synthetic data for demonstration
    np.random.seed(42)  # For reproducibility
    x = np.random.rand(100, 1) * 10  # Feature: Random numbers between 0 and 10
    y = 2.5 * x + np.random.randn(100, 1) * 2  # Target: Linear relation with noise

    # Split data into training and testing sets
    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

    # Initialize the regression model
    model = LinearRegression()

    # Train the model on the training data
    model.fit(x_train, y_train)

    # Save the model to a pickle file
    with open(MODEL_PATH, "wb") as file:
        pickle.dump(model, file)

    # Make predictions on the test set
    y_pred = model.predict(x_test)

    # Evaluate the model
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    # Print results
    print("Model Coefficients:", model.coef_)
    print("Model Intercept:", model.intercept_)
    print("Mean Squared Error (MSE):", mse)
    print("R-squared (R2):", r2)

