import  pandas as pd 
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score
import matplotlib.pyplot as plt

# read csv : 
df =pd.read_csv("supervised machine learning/Missing_Values_and_Outliers_Practice.csv")
print(df.head()) 

# check missing values  :
"""
print(df.info())
print(df.describe())
print(df.isnull().sum())
"""
# fill  missing values : 
df['Age'] =df['Age'].fillna(df['Age'].median())
df['Study_Hours'] =df['Study_Hours'].fillna(df['Study_Hours'].mean())
df['Attendance_Percent'] =df['Attendance_Percent'].fillna(df['Attendance_Percent'].median())
df['Monthly_Study_Expense'] =df['Monthly_Study_Expense'].fillna(df['Monthly_Study_Expense'].median())
df['Final_Score'] =df['Final_Score'].fillna(df['Final_Score'].mean())

# outlier : 
col =df[['Age','Study_Hours','Attendance_Percent','Monthly_Study_Expense','Final_Score']]

for i in col:
    Q1 = df[i].quantile(0.25)
    Q3 = df[i].quantile(0.75)
    IQR = Q3 - Q1
    df = df[~((df[i] < (Q1 - 1.5 * IQR)) | (df[i] > (Q3 + 1.5 * IQR)))]
    
    df[i]=df[i].clip(lower=Q1-1.5*IQR, upper=Q3+1.5*IQR)    

# 
"""
intercept  :model.intercept_  
slope  :   model.coef_



"""


