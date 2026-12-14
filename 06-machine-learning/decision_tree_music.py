# Predict which music genre a person likes from age and gender (0 = female, 1 = male)
import os
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

HERE = os.path.dirname(os.path.abspath(__file__))
data = pd.read_csv(os.path.join(HERE, "music_data.csv"))
liked = data[data["like or dislike"] == 1]

X = liked[["age", "gender"]]
y = liked["genre"]
# The dataset is tiny (14 rows), so we train on all of it and look at the predictions
model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)
print("Rows used for training:", len(X))

new_people = pd.DataFrame({"age": [15, 30], "gender": [1, 0]})
for (age, gender), genre in zip(new_people.values, model.predict(new_people)):
    print(f"age {age}, gender {gender} -> genre {genre}")
