from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import sklearn
import seaborn as sns

DATA = Path(__file__).parent
apt = pd.read_csv(DATA/"apartments.csv")
churn_raw = pd.read_csv(DATA/"churn.csv")
churn = churn_raw.copy()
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
# ---------------------------------------------------------------

# Excercise 5
# Predict the price of a new apartment: 65 m², 3 rooms, floor 2, built 1995, in Luthagen, 1.8 km from
# the centre, with balcony, fee 3500 kr. Tip: build a one-row DataFrame with exactly the same columns as X.

# Steps: 1. Create one new input data 2. Run predict on moeld reg for the created input
new_input = pd.DataFrame({
    'area_m2': [65],
    'rooms': [3],
    'floor': [2],
    'year_built': [1995],
    'distance_center_km': [1.8],
    'balcony': [1],
    'monthly_fee_kr': [3500],
    'district_Centrum': [0],
    'district_Eriksberg': [0],
    'district_Gottsunda': [0],
    'district_Luthagen': [1],
    'district_Sävja': [0]
})
print(reg.predict(new_input))
# Ans: Predicted price of new apt: 32,96,615 kr
# ------------------------------------------------------

# Excercise 6
# Now the webshop. How many customers churned (left) and how many stayed? Use value_counts()
# on churned.
print(churn.head())
print(churn.shape)
print(churn['churned'].value_counts())
# Ans: left = 166, stayed = 834

# -------------------------------------------------------
# Excercise 7
# Classification: X is all columns except customer_id and churned, y is churned. Split with
# test_size=0.2, random_state=42 and stratify=y. Train a LogisticRegression(max_iter=1000) and print the accuracy on the test data.
X = churn.drop(columns=['customer_id', 'churned'])
y = churn['churned']
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)
clas_model = LogisticRegression(max_iter=1000)
clas_model.fit(X_train, y_train)
print(clas_model.score(X_test, y_test))
# Ans: Accuracy : 0.86

# -------------------------------------------------------------
# Excercise 8
# Print predict_proba for the first 5 test customers next to the prediction. What do the two numbers
# in each row mean?

# Steps: 1. create input with first 5 test customers 2. predit on class_model
input_customers = X_test.head(5)
print(clas_model.predict(input_customers),
      clas_model.predict_proba(input_customers))
# Ans: [0 0 0 0 0] All 5 customers predicted to stay, predict.proba() gives the probability of staying and churning
# ----------------------------------------------------------------

# Excercise 9
# Train a DecisionTreeClassifier(max_depth=3, random_state=42) on the same data. Compare its
# accuracy with the logistic regression.

tree_model = DecisionTreeClassifier(max_depth=3, random_state=42)

tree_model.fit(X_train, y_train)
print(tree_model.score(X_test, y_test))
# Ans: Accuracy 0.855 (Almost matches with Logistic Regression model)

# -------------------------------------------------------------------
# Excercise 10
# Print the tree as text with export_text(tree, feature_names=list(Xc.columns)). Which feature does
# the tree ask about first? Does that make sense for a webshop?

print(export_text(tree_model, feature_names=list(X.columns)))
# Ans: days_since_last_order <= 185.50
# ------------------------------------------------------------------

# Excercise 11
# Unsupervised: use KMeans(n_clusters=3, n_init=10, random_state=42) to find 3 groups of
# customers, using only orders_last_year and avg_order_value. Scale them first with StandardScaler.
# Add the group as a new column and print the average of each group with groupby. Describe the
# three groups in words.

# Steps: 1. The model to create is KMean(n_clusters=3,n_init=10,random_state=42)
# 2. Input 'orders_last_year' and 'avg_order_value'
# 3. Use standardsscaler to weigh decision on the same kind of output
X_clus = pd.DataFrame(churn[['orders_last_year', 'avg_order_value']])
k_means_clus_model = KMeans(n_clusters=3, n_init=10, random_state=42)
scaled_input = StandardScaler().fit_transform(X_clus)
churn['churn_group'] = k_means_clus_model.fit_predict(scaled_input)
print(churn['churn_group'])
print(churn.groupby('churn_group')[
      ['orders_last_year', 'avg_order_value', 'churned']].agg(['count', 'mean']))

# Ans: group 0 (527 customers) - 5 orders and 456 kr order value, group 1(291 customers) - 11 orders and 460 kr order value, group 2 (182 customers)- 7 orders and 960 order value
# Ans: group 0 has less orders and less order value, group 1 has high orders but less order value, group 1 has medium orders but high value
# Ans: group group 0 has the highest churned average 0.21. ( 21% of customer might leave)

# ---------------------------------------------------------

# Exercise 12 (challenge)
# Try KNeighborsClassifier with n_neighbors 1, 5 and 15 on the churn data. Print the accuracy for
# each. Which k is best?

# Plan steps: step 1: Identify input (X - all except customer id and churned, y- churned)
# step 2: Use KNeighborsClassifier with n_neighbours
X_neigh = churn_raw.drop(columns=['customer_id', 'churned'])
y_neigh = churn_raw['churned']
X_neigh_train, X_neigh_test, y_neigh_train, y_neigh_test = train_test_split(
    X_neigh, y_neigh, test_size=0.2, random_state=42, stratify=y)
print(len(X_neigh_train), len(y_neigh_train),
      len(X_neigh_test), len(y_neigh_test))
k_neigh_model1 = KNeighborsClassifier(n_neighbors=1)
k_neigh_model1.fit(X_neigh_train, y_neigh_train)
print(k_neigh_model1.score(X_neigh_test, y_neigh_test))
Ans: 0.745

k_neigh_model2 = KNeighborsClassifier(n_neighbors=5)
k_neigh_model2.fit(X_neigh_train, y_neigh_train)
print(k_neigh_model2.score(X_neigh_test, y_neigh_test))
Ans: 0.83

k_neigh_model3 = KNeighborsClassifier(n_neighbors=15)
k_neigh_model3.fit(X_neigh_train, y_neigh_train)
print(k_neigh_model3.score(X_neigh_test, y_neigh_test))
Ans: 0.83

k_neigh_model4 = KNeighborsClassifier(n_neighbors=50)
k_neigh_model4.fit(X_neigh_train, y_neigh_train)
print(k_neigh_model4.score(X_neigh_test, y_neigh_test))
Ans: 0.835
# Ans: Accuracy for k=1 (0.745),k=5 (0.83), k=15 (0.83), k=50(0.835)
# Ans: K=5,15 best with Accuracy (0.83), k=1(0.745) is the worst, k=50  (0.835) same as model stays

# -----------------------------------------
