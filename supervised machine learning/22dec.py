# linear  regression  : 
"""
Y = MX + C 

Y = predict 
M = slope 
X = input / independent variable
C = intercept
"""

from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler 
from sklearn.model_selection import train_test_split 
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# read csv : 

df= pd.read_csv("supervised machine learning/Employee_Salary_Regression.csv")
print(df.head()) 

# data preprocessing : 
print(df.info())
print(df.describe())
print(df.isnull().sum())

# graph : 
plt.figure(figsize=(10,5))
plt.plot(df['Experience'], 
         df['Salary'],
         color='red',
         marker='o',
         linestyle='--')
plt.xlabel('Experience')
plt.ylabel('Salary')
plt.title('Experience vs Salary')
plt.show()

# feature selection :
X = df[['Experience']]
y= df['Salary']

# data split :
X_train, X_test, y_train, y_test = train_test_split(X, 
                                                    y, 
                                                    test_size=0.2, 
                                                    random_state=42)

# model : 
model = LinearRegression()
model.fit(X_train, y_train)

# prediction : 
y_pred = model.predict(X_test)
print("y_pred : ", y_pred)

# evaluation :
print('Mean Squared Error : ', mean_squared_error(y_test, y_pred))
print('R2 Score : ', r2_score(y_test, y_pred))
print('Mean Absolute Error : ', mean_absolute_error(y_test, y_pred))

# prediction : 
new_data = [[2.5]]

result =model.predict(new_data)
print("result : ", result)

# acutal vs  predicted    : sctter with line plot

