import os
HERE = os.path.dirname(os.path.abspath(__file__))
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_squared_error
from sklearn.tree import DecisionTreeRegressor
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import StandardScaler
import tkinter as tk
from tkinter import messagebox


# Load the dataset
movies_df = pd.read_csv(os.path.join(HERE, 'movies_with_missing_values.csv'))

# Split the 'Genre' column and create binary columns
genres_split = movies_df['Genre'].str.split(',', expand=True)
genres_split.columns = [f'Genre{i+1}' for i in range(genres_split.shape[1])]

# Concatenate the new genres columns with the original DataFrame
movies_df = pd.concat([movies_df, genres_split], axis=1)

# Drop the original 'Genre' column if needed
# movies_df = movies_df.drop('Genre', axis=1)

# Display the updated DataFrame
print(movies_df.head())

# Split the 'Actors' column and create binary columns
actors_split = movies_df['Actors'].str.split(',', expand=True)
actors_split.columns = [f'Actor{i+1}' for i in range(actors_split.shape[1])]

# Concatenate the new genres columns with the original DataFrame
movies_df = pd.concat([movies_df, actors_split], axis=1)


# Check for missing values in the 'Rating' column
missing_ratings = movies_df[movies_df['Rating'].isnull()]

# Handle missing values (for simplicity, let's fill with the mean rating)
movies_df['Genre2'].fillna("None", inplace=True)
movies_df['Genre3'].fillna("None", inplace=True)
movies_df['Actor4'].fillna("None", inplace=True)

# Label encoding for features
label_encoders = {}
for col in ['Genre1', 'Genre2', 'Genre3', 'Director', 'Actor1', 'Actor2', 'Actor3', 'Actor4']:
    label_encoder = LabelEncoder()
    movies_df[col] = label_encoder.fit_transform(movies_df[col].astype(str))
    label_encoders[col] = label_encoder


# Scatter plot for Votes vs Rating
plt.scatter(movies_df['Votes'], movies_df['Rating'], alpha=0.5)
plt.title('Scatter Plot: Votes vs Rating')
plt.xlabel('Votes')
plt.ylabel('Rating')
plt.show()

# Split the dataset into known and unknown ratings
known_ratings = movies_df[movies_df['Rating'].notnull()]
unknown_ratings = movies_df[movies_df['Rating'].isnull()]

# Choose features (X) and target variable (y) for known ratings
X_train = known_ratings[['Votes', 'Genre1', 'Genre2', 'Genre3', 'Actor1', 'Actor2', 'Actor3', 'Actor4', 'Director']]
y_train = known_ratings['Rating']

# Features for unknown ratings
X_unknown = unknown_ratings[['Votes', 'Genre1', 'Genre2', 'Genre3', 'Actor1', 'Actor2', 'Actor3', 'Actor4', 'Director']]

# Initialize and train the Linear Regression model
linear_model = LinearRegression()
linear_model.fit(X_train, y_train)

# Predict ratings for the unknown ratings
predicted_ratings = linear_model.predict(X_unknown)


# Assigning the predicted ratings back to the DataFrame (optional)
movies_df.loc[movies_df['Rating'].isnull(), 'Rating'] = predicted_ratings

# Compare with actual values
# Load the second CSV file which contains the actual ratings
'''
# You can compare using various methods, such as computing the mean squared error
mse = mean_squared_error(movies_df_actual['Rating'], movies_df['Rating'])
print(f"Mean Squared Error: {mse}")

# Initialize the Decision Tree model
decision_tree_model = DecisionTreeRegressor()

# Train the model
decision_tree_model.fit(X_train, y_train)

# Extract feature importances
feature_importances = decision_tree_model.feature_importances_

# Create a bar plot of the feature importances
features = X_train.columns
plt.figure(figsize=(12, 6))
plt.bar(features, feature_importances, color='skyblue')
plt.title('Feature Importances in Predicting Movie Ratings')
plt.xlabel('Features')
plt.ylabel('Importance')
plt.xticks(rotation=45)
plt.show()


# Select features
features = ['Rating', 'Genre1', 'Genre2', 'Genre3', 'Votes', 'Director', 'Actor1', 'Actor2', 'Actor3', 'Actor4']
X = movies_df[features].copy()



# Standard scaling for numerical features
scaler = StandardScaler()
X[['Rating', 'Votes']] = scaler.fit_transform(X[['Rating', 'Votes']])


knn = NearestNeighbors(n_neighbors=5, algorithm='auto').fit(X)

def recommend_movies(movie_title):
    if movie_title in movies_df['Title'].values:
        movie_index = movies_df[movies_df['Title'] == movie_title].index[0]
        distances, indices = knn.kneighbors(X.iloc[movie_index].to_numpy().reshape(1, -1))
        recommended_movies = [movies_df.iloc[i]['Title'] for i in indices[0] if i != movie_index]
        return '\n'.join(recommended_movies)
    else:
        return "Movie not found in the dataset."

def on_recommend():
    movie_title = entry.get()
    recommendations = recommend_movies(movie_title)
    messagebox.showinfo("Recommendations", recommendations)

# Set up the Tkinter GUI
root = tk.Tk()
root.title("Movie Recommender System")

label = tk.Label(root, text="Enter a Movie Title:")
label.pack()

entry = tk.Entry(root)
entry.pack()

recommend_button = tk.Button(root, text="Recommend", command=on_recommend)
recommend_button.pack()

root.mainloop()


'''