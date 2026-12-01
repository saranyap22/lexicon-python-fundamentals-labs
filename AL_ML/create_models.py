from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import sklearn
import seaborn as sns

DATA = Path(__file__).parent
apt = pd.read_csv(DATA/"apartments.csv")
print(sklearn.__version__)
# Ans: 1.9.1
print(pd.__version__)
# Ans: 3.0.5

print(apt.head())
# Ans: Top 5 rows of apt data

print(apt.shape)
# Ans: 400 rows and 9 columns

print(apt['price_kr'].describe())
# Ans: Cheapest: 4,50,000 kr, Most expensive: 54,60,000 Kr, Average: 30,61,000 kr

# Which district has the highest average price? (How much a typical apartment cost among all the districts? - group by district, then find the average, sort by average decending)
district_average = apt.groupby(
    'district')['price_kr'].mean().sort_values(ascending=False)
print(district_average.head(1), district_average.tail(1))
# Ans: highest average : Centrum - 4.4 million, cheapest average: Savja - 2.7 million


# Find the Suitable Features(X) and Label(Y). Find right ML Model(Regression / Classification)
print(apt.head(5))
# Ans: Features(area_m2, year_built,district), ML Model - Regression( Since the output is number)


# For each case, say if it's supervised or unsupervised, and if supervised, regression or
# classification.
# a) Guess tomorrow's temperature: Supervised Regression

# b) Sort emails into spam / not spam: Supervised Classification

# c) Find groups of similar customers, without any labels: Unsupervised Clustering

# d) Guess how many minutes a delivery will take: Supervised Regression

# e) Decide if a photo shows a cat or a dog: Supervised Classification

# f) Find unusual bank transactions without knowing which ones are fraud: Unsupervised Anamaly detection

# -------------------------------------------------------------
# Scatterplot Diagram
# Pyployt version
fig, ax = plt.subplots(figsize=(10, 5))

plt.scatter(apt['area_m2'], apt['price_kr'])
plt.show()

fig, ax = plt.subplots(figsize=(10, 5))

sns.scatterplot(data=apt, x='area_m2', y='price_kr', ax=ax)
ax.set_title('The bigger apartment cost more, but the price varies')
plt.show()

# --------------------------------------------------------

# Your first model. Train a LinearRegression with only area_m2 as the feature. Print model.coef_ and
# model.intercept_. What does the coefficient mean in kronor?

model = LinearRegression()
model.fit(apt[['area_m2']], apt['price_kr'])
print(model.coef_, model.intercept_)
# Ans: Each extra sq m adds 38172 kr

# ---------------------------------

print(model.predict(pd.DataFrame({'area_m2': [70]})))
# Ans: 3.16 million
# calc = ((coef * 70) + intercept)

# -----------------------------------

print(model.predict(pd.DataFrame({'area_m2': [30, 70, 120]})))
# 1639471 kr,3166354 kr,5074958 kr
# Calc = 120 -70 = 50 : 5074958 - (50 * coeff) = 1908604 kr

# ---------------------------------------------

new_model = LinearRegression()
new_model.fit(apt[['area_m2', 'distance_center_km']], apt['price_kr'])
print(new_model.coef_, new_model.intercept_)
print(new_model.predict(pd.DataFrame(
    {'area_m2': [70], 'distance_center_km': [8]})))
print(new_model.predict(pd.DataFrame(
    {'area_m2': [70], 'distance_center_km': [1]})))
# Ans: 70 m2 apt 8km from  center - 2714093 kr
# Ans: 70 m2 apt 1km from  center - 3502956 kr
# Ans: Difference in price: 7,88,863 kr

# ------------------------------------------------

# DAY2
# Exercise 1
# Prepare the apartments. y is price_kr. X is all the other columns. district is text, so turn it into
# numbers with pd.get_dummies(..., dtype=int). Print X.columns.

# Steps: 1. convert district column from text to int 2. Use all the column except price_kr as features(X) 3. Use price_kr as the label 4. print X.columns

apt_dummies = pd.get_dummies(apt, dtype=int)
X = apt_dummies.drop(columns=['price_kr'])
print(X.columns)
# Ans: Five columns in district created with values 0s and 1s

# ------------------------------------------------------------
# Exercise 2
# Split into training and test data: test_size=0.2, random_state=42. Print how many rows each part has.
y = apt['price_kr']
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)
print(X_test.shape, X_train.shape, y_test.shape, y_train.shape)
# Ans: train rows - 320, test rows - 80
# ----------------------------------------------------------

# Excercise 4
# Train a LinearRegression on the training data. Print the R² score on the test data with
# model.score(X_test, y_test).

reg = LinearRegression()
reg.fit(X_train, y_train)
print(reg.score(X_test, y_test))
# Ans:  R2 share of error removed - 0.932

# ------------------------------------------------------------
# Excercise 4

# Print each coefficient next to its column name: pd.Series(reg.coef_, index=X.columns). How much
# does a balcony add? How much does one extra km from the centre cost?
print(pd.Series(reg.coef_, index=X.columns))

# Ans: balcony add cost +146376 kr, every km from centre add cost -108986 kr, same area  more rooms cost -59924 (more rooms means smaller room)
#---------------------------------------------------------------