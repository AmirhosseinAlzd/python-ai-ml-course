

import os                     
import numpy as np   
from skimage.io import imread
from skimage.transform import resize 
from sklearn.model_selection import train_test_split  
from sklearn.neighbors import KNeighborsClassifier  
from sklearn.metrics import accuracy_score           

# -----------------------------
# 🐱🐶 2. مسیر پوشه‌ها
# -----------------------------
HERE = os.path.dirname(os.path.abspath(__file__))
cat_path = os.path.join(HERE, "cats")
dog_path = os.path.join(HERE, "dogs")

data = []  
labels = [] 


for file in os.listdir(cat_path):                
    img = imread(os.path.join(cat_path, file))   
    img_resized = resize(img, (100, 100))      
    img_flatten = img_resized.flatten()          
    data.append(img_flatten)                
    labels.append(0)                        


for file in os.listdir(dog_path):
    img = imread(os.path.join(dog_path, file))
    img_resized = resize(img, (100, 100))
    img_flatten = img_resized.flatten()
    data.append(img_flatten)
    labels.append(1)  


data = np.array(data)
labels = np.array(labels)

print("تعداد کل تصاویر:", len(data))


X_train, X_test, y_train, y_test = train_test_split(
    data, labels, test_size=0.2, random_state=42
)


k = 3  # تعداد همسایه‌ها
model = KNeighborsClassifier(n_neighbors=k)
model.fit(X_train, y_train) 



y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"دقت مدل با k={k}: {accuracy * 100:.2f}%")

test_image_path = os.path.join(HERE, "test.jpg")  
test_img = imread(test_image_path)
test_img_resized = resize(test_img, (100, 100))
test_img_flat = test_img_resized.flatten().reshape(1, -1)  

prediction = model.predict(test_img_flat)

if prediction[0] == 0:
    print('it is cat')
else:
    print('it is dog')
