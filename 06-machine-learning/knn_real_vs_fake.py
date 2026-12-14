from sklearn.neighbors import KNeighborsClassifier
import numpy as np
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

# Define the data
x_train = np.array([[800, 4.5], [50, 3.8], [1000, 4.9], [30, 3.5], [500, 4.7], [80, 4.2], [600, 4.8], [60, 3.6]])
y_train = np.array([1, 0, 1, 0, 1, 0, 1, 0])

# Initialize and fit KNN classifier
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(x_train, y_train)

# Test data
x_test = np.array([[700, 4.6], [40, 4.1]])
y_test = np.array([1, 0])

# Predictions
y_pred = knn.predict(x_test)

# Accuracy
print("Accuracy score:", accuracy_score(y_test, y_pred))

# Plotting the scatter diagram
plt.scatter(x_train[:, 0], x_train[:, 1], c=y_train, cmap=plt.cm.coolwarm, label='Training Data')
plt.scatter(x_test[:, 0], x_test[:, 1], c='black', marker='x',  label='Test Data')
plt.xlabel('price')
plt.ylabel('rate')

# Customizing legend
legend_elements = [plt.Line2D([0], [0], marker='o', color='w', label='Original', markerfacecolor='red', markersize=10),
                   plt.Line2D([0], [0], marker='o', color='w', label='Fake', markerfacecolor='blue', markersize=10),]
plt.legend(handles=legend_elements, loc='best')

plt.show()