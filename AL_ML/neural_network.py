from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import confusion_matrix

DATA = Path(__file__).parent
digits = load_digits()
churn = pd.read_csv(DATA/"churn.csv")

# Exercise 1
# Look at the data: print digits.data.shape and digits.target[:10]. Then show the first image with
# plt.imshow(digits.images[0], cmap="Greys") and plt.show()
print(type(digits.data))
print(pd.DataFrame(digits.data).head())
print(digits.data.shape)
print(digits.target[:10])
plt.imshow(digits.images[0], cmap="Greys")
plt.show()
print(digits.target[1])
plt.imshow(digits.images[1], cmap="Greys")
plt.show()
print(digits.target[100])
plt.imshow(digits.images[100], cmap="Greys")
plt.show()

# ----------------------------------------------------

# Exercise 2
# Split the digits with test_size=0.2, random_state=42 and stratify. Train a
# LogisticRegression(max_iter=5000) as a baseline and print the accuracy.
X = digits.data
y = digits.target
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)
digit_log_model = LogisticRegression(max_iter=5000)
digit_log_model.fit(X_train, y_train)
print(digit_log_model.score(X_test, y_test))
# Ans: accuracy 0.95 ( This model predicts 95% of correct answer)

# ------------------------------------------
# Exercise 3
# Your first neural network: MLPClassifier(hidden_layer_sizes=(50,), max_iter=1000,
# random_state=42). Scale the pixels first: divide X by 16 (the largest pixel value). Print the accuracy.
X = digits.data
y = digits.target
X_scaled = (digits.data / 16)
print(X_scaled.max(), X_scaled.min())
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42, stratify=y)
mlp_model = MLPClassifier(hidden_layer_sizes=(
    50,), max_iter=1000, random_state=42)
mlp_model.fit(X_train, y_train)
print(mlp_model.predict(X_test))
print(mlp_model.score(X_test, y_test))
# Ans: 0.975 ( When I have not scaled my data)
# Ans: 0.982 (After scaling the input)

# ----------------------------------------------------
# Exercise 4
# Print the confusion matrix for the network. Which digits does it mix up?
prediction = mlp_model.predict(X_test)
print(prediction, len(X_test))
confuction_matrix = confusion_matrix(y_test, prediction)
print(pd.DataFrame(confuction_matrix))

# Ans : The big numbers are on the disgonal (Correct predition)
# Ans: The row shows the digit and the coloumn show the prediction
# Ans: 1 predicted as 8 2 times(mix of 1 and 8 - confusion)
# Ans: 0 predicted as 4 1 times(mix of 0 and 4 - confusion)
# Ans: 6 predicted as 8 1 times(mix of 6 and 8 - confusion)
# ------------------------------------------------------
