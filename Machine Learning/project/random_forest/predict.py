import pickle
import pandas as pd

model = pickle.load(open('random_forest_model.pkl', 'rb'))  # Load the trained model

student_data =pd.DataFrame({
    'IQ': [120, 110, 130],  # Example IQ scores,
    'CGPA': [8.5, 7.0, 9.0],  # Example CGPA scores
    '10th_Marks': [85, 75, 90],  # Example 10th grade marks
    'Communication_Skills': [4, 3, 5]  # Example communication skills ratings
}) 


predictions = model.predict(student_data)  # Make predictions using the model
probabilities = model.predict_proba(student_data)  # Get prediction probabilities

print(student_data.iloc[0])  # Print the first student's data
print(f"Predictions: {predictions}")  # Print the predictions
print(f"Prediction Probabilities: {probabilities}")  # Print the prediction probabilities