import  pandas as pd 
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import  matplotlib.pyplot as plt
import  seaborn as sns
# read csv : 
df =pd.read_csv("supervised machine learning/student_performance_ml.csv")
# print(df.head())

# check data missing  value , stats  : 
"""
print(df.info())
print(df.describe())
print(df.isnull().sum())
"""

# featutre  selection  : 
# X=df[['Study_Hours','Attendance','Previous_Score','Sleep_Hours','Assignments_Completed']] 
X=df.drop(['Exam_Score'],axis=1)
y= df['Exam_Score']

# train-test split : 
X_train,X_test,y_train,y_test=train_test_split(X,
                                               y,
                                               test_size=0.2,  # 20 % test  80 % train 
                                               random_state=0)

# print("x_train : ",X_train)
# print("x_test : ",X_test)
# print("y_train : ",y_train)
# print("y_test : \n",y_test) 

# graph  : 
"""
plt.figure(figsize=(10,5))
sns.scatterplot(data=df,
                x='Study_Hours',
                y='Exam_Score')
plt.plot(df['Study_Hours'],df['Exam_Score'])
plt.xlabel("Study Hours")
plt.ylabel("Exam Score")
plt.show()
"""

# model :  
model=LinearRegression()
model.fit(X_train,y_train)

# predict :
y_pred=model.predict(X_test)
print("y_pred : \n",y_pred)
print("y_test : \n",y_test)

# evalution  : 

# score :
print("score : ",model.score(X_test,y_test))



