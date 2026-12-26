"""
1. simple  linear regression : one  indep vs  1 dep  
            graph :  straight line 
            equation : y = mx + c
            decide : graph
2. multiple linear regression : one or more than one  indep vs  one  dep  
            graph :  non straight line
            equation : y = m1x1 + m2x2 + ... + c 
            deciode : VIF  ----> >5 check for multicollinearity
            
3.polynomial regression : 
           
   
"""

import matplotlib.pyplot as plt
import pandas as pd 
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.preprocessing import PolynomialFeatures

# readcsv : 
df =pd.read_csv("supervised machine learning/polynomial_regression_practice_dataset.csv")

# graph : 
"""
plt.plot(
    df['House_Area_sqft'], 
    df['House_Price_Lakh'],
    color = 'red',
    marker = 'o',
    linewidth = 2
)
plt.show()
"""
# split :

# readcsv : 
df =pd.read_csv("supervised machine learning/polynomial_regression_practice_dataset.csv")

# graph : 
"""
plt.plot(
    df['House_Area_sqft'], 
    df['House_Price_Lakh'],
    color = 'red',
    marker = 'o',
    linewidth = 2
)
plt.show()
"""

# feature selection  : 
X=df[['House_Area_sqft']]
y=df['House_Price_Lakh'] 

# split  : 
X_train, X_test, y_train, y_test = train_test_split(X, 
                                                    y, 
                                                    test_size=0.3, 
                                                    random_state=42)

#model : 
model = LinearRegression()
model.fit(X_train, y_train)

# evaluation : 
y_pred = model.predict(X_test)
print("===============Linear Regression===============\n")
print("MSE : ", mean_squared_error(y_test, y_pred))
print("MAE : ", mean_absolute_error(y_test, y_pred))
print("R2 : ", r2_score(y_test, y_pred))

# prediction :
print(model.predict([[1250]]))

# polynomial regression :
model_poly = PolynomialFeatures(degree=2)
X_poly = model_poly.fit_transform(X_train)
X_poly_test =model_poly.transform(X_test)

#model : 
model= LinearRegression()
model.fit(X_poly, y_train)

# evaluation :
y_poly_pred = model.predict(X_poly_test)
print("===============Polynomial Regression===============\n")
print("MSE : ", mean_squared_error(y_test, y_poly_pred))
print("MAE : ", mean_absolute_error(y_test, y_poly_pred))
print("R2 : ", r2_score(y_test, y_poly_pred))

#prediction :
print(model.predict(model_poly.fit_transform([[1250]])))

# case study  : 1. simple  2. multiple 3. polynomial ----> vif 
