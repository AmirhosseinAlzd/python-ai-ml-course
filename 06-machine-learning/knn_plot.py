from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import LabelEncoder
import pandas as pd

# Define the training data
train_data = {
    'name': ['Jenifer', 'Rafael', 'Gonzales', 'Rozita'],
    'invest': [4000, 2100, 4400, 10000],
    'age': [31, 20, 63, 40],
    'job': ['teacher', 'programmer', 'taxidriver', 'Bussinesman'],
    'gender': ['f', 'm', 'm', 'f'],
    'income': [1300, 400, 3700, 3000],
    'class': ['B', 'B', 'C', 'A']
}

train_df = pd.DataFrame(train_data)

# Define the test data
test_data = {
    'name': ['Rahul'],
    'invest': [5100],
    'age': [37],
    'job': ['Chef'],
    'gender': ['m'],
    'income': [1990]
}

test_df = pd.DataFrame(test_data)
#print(train_df)
# Combine training and test data for label encoding
combined_df = pd.concat([train_df, test_df])

# Encode categorical variables
le_job = LabelEncoder()
le_gender = LabelEncoder()

combined_df['job'] = le_job.fit_transform(combined_df['job'])
combined_df['gender'] = le_gender.fit_transform(combined_df['gender'])

# Split the combined data back into training and test sets
train_df = combined_df.iloc[:len(train_df)]
test_df = combined_df.iloc[len(train_df):]
#print(train_df)
# Create the k-NN classifier
knn_classifier = KNeighborsClassifier(n_neighbors=3)

# Train the classifier
X_train = train_df[['invest', 'age', 'job', 'gender', 'income']]
y_train = train_df['class']
knn_classifier.fit(X_train, y_train)

# Make predictions for the test data
X_test = test_df[['invest', 'age', 'job', 'gender', 'income']]
predicted_class = knn_classifier.predict(X_test)

# Print the predicted class for the last entry in the test data
print("Predicted class for the last entry in the test data:", predicted_class[0])


import matplotlib.pyplot as plt

# Scatter plot for training data
colors = {'A': 'red', 'B': 'blue', 'C': 'green'}

for class_label, color in colors.items():
    subset_train = train_df[train_df['class'] == class_label]
    plt.scatter(subset_train['age'], subset_train['income'], label=f'Training Data - Class {class_label}', color=color)

# Scatter plot for test data
plt.scatter(X_test['age'], X_test['income'], label='Test Data', color='black', marker='x')

# Add labels and legend
plt.xlabel('Age')
plt.ylabel('Income')
plt.legend()

# Show the plot
plt.show()