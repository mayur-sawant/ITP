import pandas as pd
import pickle
from sklearn.ensemble import RandomForestClassifier      
from sklearn.model_selection import GridSearchCV, cross_val_score, train_test_split    
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix     

df = pd.read_csv('placement.csv')  # Load your dataset   

features = ['IQ','CGPA','10th_Marks','Communication_Skills']

X = df[features]  # Features
Y = df['Placed']

x_train, x_test, y_train, y_test = train_test_split(X, Y, test_size=0.2, random_state=42)  # Split the dataset 

print(f"train size : {len(x_train)}, test size : {len(x_test)}")  # Print the sizes of train and test sets  


baseline = RandomForestClassifier(random_state=42)
baseline.fit(x_train, y_train)  # Train the model
baseline_acc = accuracy_score(y_test, baseline.predict(x_test))  # Evaluate the model
print(f"Baseline Accuracy : {baseline_acc}")  # Print the accuracy of the model


param_grid = {
    "n_estimators": [100, 200],  # Number of trees in the forest
    "max_depth": [None, 10],  # Maximum depth of the tree
    "min_samples_split": [2, 5],  # Minimum number of samples required to split an internal node
    "min_samples_leaf": [1, 2],  # Minimum number of samples required to be at a leaf node
    "max_features": ["sqrt", None]  # Number of features to consider when looking for the best split
}

grid_search = GridSearchCV(estimator=baseline, param_grid=param_grid, cv=5, n_jobs=-1, scoring='accuracy')  # Initialize GridSearchCV
grid_search.fit(x_train, y_train)  # Fit the model with grid search 

print(f"Best Parameters : {grid_search.best_params_}")  # Print the best parameters found by grid search
print(f"Best Cross-Validation Accuracy : {grid_search.best_score_}")  # Print the best cross-validation accuracy    

best_model = grid_search.best_estimator_  # Get the best model from grid search
y_pred = best_model.predict(x_test)  # Make predictions on the test set

print(f"\ntuned model accuracy : {accuracy_score(y_test, y_pred)}")  # Print the accuracy of the tuned model    
print(f"improvement in accuracy : {accuracy_score(y_test, y_pred) - baseline_acc}")  # Print the improvement in accuracy    

print("\nClassification Report :\n", classification_report(y_test, y_pred))  # Print the classification report
print("\nConfusion Matrix :\n", confusion_matrix(y_test, y_pred))   

cv_scores = cross_val_score(best_model, X, Y, cv=5)  # Perform cross-validation
print(f"\nCross-Validation Scores : {cv_scores}")  # Print the cross-validation

importance = pd.Series(best_model.feature_importances_, index=features)  # Get feature importances
print(f"\nFeature Importances :\n{importance.sort_values(ascending=False)}")  # Print the feature importances

pickle.dump(best_model, open('random_forest_model.pkl', 'wb'))  # Save the best model to a file
print("\nModel saved as 'random_forest_model.pkl'")  # Print confirmation of model saving