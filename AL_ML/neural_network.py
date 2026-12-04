from pathlib import Path
import pandas as pd
import numpy as np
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

# Exercise 5
# Try different network sizes: (5,), (20,), (100,) and (100, 50). Print the accuracy for each. Does
# bigger always mean better?
layer_list = [(5,), (20,), (100,), (100, 50)]

for layer in layer_list:
    mlp_model2 = MLPClassifier(
        hidden_layer_sizes=layer, max_iter=1000, random_state=42)
    mlp_model2.fit(X_train, y_train)
    print(mlp_model2.score(X_test, y_test))
# Ans: (5,) - 0.928, (20,) - 0.981, (100,) - 0.981, (100,50) - 0.981
# Warning : ConvergenceWarning: Stochastic Optimizer: Maximum iterations (1000)

# -----------------------------------------------------
# Exercise 6
# Plot how the network learned: plt.plot(mlp.loss_curve_), with 'epoch' and 'loss' as axis labels. What
# happens to the loss over time? How many epochs did it train (mlp.n_iter_)?
plt.plot(mlp_model.loss_curve_)
plt.show()
print(mlp_model.n_iter_)

# Ans: The loss started at 2.0, drops fast at the start and flattens out.
# Ans: Training stopped when the loss does not improve any more at 350 epochs.

# --------------------------------------------------------
# Exercise 7
# Find the first test image the network gets wrong. Show it, and print the real digit and the
# network's guess. Would you have guessed right?

print(type(prediction), type(y_test))
mask = prediction != y_test
print(y_test.shape)
print(np.where(mask))
# Ans: 36 is the fist position of failed test
print(prediction[36], y_test[36])
# Ans: The real Digit is 6 Guessed as 8
plt.imshow(X_test[36].reshape(8, 8), cmap="Greys")
plt.show()

# -----------------------------------------------------
