import pandas as pd 
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from statsmodels.stats.outliers_influence import variance_inflation_factor
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score
from sklearn.metrics import mean_absolute_error

"""
feature vs  label  
indepedent  vs  dependent 
linear regression  : formula   
what  is  slope  and  intercept ? 
what is  difference  between  simple  and  multiple  linear  regression ?
what  is  REF  why we can use ?? 
what  is  VIF  why we can use ??
why training  is  important  ??  explain the  train  test  xtrain ytrain xtest ytest. 
what is underfitting  and  overfitting  ??  
evaluation  methods and  why  we use evaluation  methods ?? 
flow of  linear  regression  : like  read csv  etc ....... 
what is  predict ??  
one hot encoding , label encoding , ordinal encoding , why we use ??
why scale is  importantant :---> Standardscaler , minmaxscaler , why we use ??


VIF : 
Why is VIF important?
1. Detects multicollinearity.
2. Helps identify highly correlated independent variables.
3. Reduces instability in regression coefficients.
4. Helps improve interpretation of regression results.

What should we do if VIF is high?
- Remove one of the highly correlated independent variables if appropriate.
- Combine related variables where meaningful.
- Use PCA for dimensionality reduction.

"""

# read csv : 
df =pd.read_csv("supervised machine learning/house_price_multiple_regression.csv")
# print(df.head())

# x features  : 
X =df[['Area_sqft',
       'Bedrooms', 
       'Age_years',
       'Distance_to_city_km']]
y=df[['Price_lakhs']]

# VIF : 
vif = pd.DataFrame()
vif['vif_features'] =X.columns
vif['VIF'] = [variance_inflation_factor(X.values, i) 
              for i in range(X.shape[1])]


print("VIF : ",vif)

# split  : 
X_train,X_test,y_train,y_test =train_test_split(X,
                                                y,
                                                test_size=0.2,
                                                random_state=42)

# model  : 
model =LinearRegression()
model.fit(X_train,y_train)

# evalation   : 
y_pred =model.predict(X_test)
print("R2 : ",r2_score(y_test,y_pred))
print("MAE : ",mean_absolute_error(y_test,y_pred))
print("MSE : ",mean_squared_error(y_test,y_pred))

# predict : 
print("Predicted Price : ",model.predict([[2000,3,22,16.6]]))
