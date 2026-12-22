import  pandas as pd  
from sklearn.model_selection import train_test_split 
from sklearn.preprocessing import StandardScaler,MinMaxScaler
from sklearn.datasets import load_breast_cancer 
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import mean_squared_error,mean_absolute_error,r2_score
from sklearn.feature_selection import RFE
from sklearn.metrics import accuracy_score
"""
df =pd.DataFrame({
    'bedrooms' : [1,2,3,4,5,6] ,
    "price" : [2000000,4000000,6000000,8000000,10000000,12000000]
})

# scale  data using minmax scaler : 

scaler = MinMaxScaler()   # x - x(min) / xmax - xmin 
df_scaled = scaler.fit_transform(df)   # xstd *max -min + min 

# dataframe : 

df_min_max_dataframe = pd.DataFrame(df_scaled,
                                    columns=df.columns)
print(df_min_max_dataframe)

"""
# note : when i use standard scaler  i  get  answer range of  -1 to 1 and when i use  min-max scler  then  i get answer range  of  between  0 to  1.

# knn : k nearest neighbor -----> distance  based algorithm
"""
| IMDb Rating              | Duration | Genre  |
| ------------------------ | -------- | ------ |
| 8.0 (Mission Impossible) | 160      | Action | 46
| 6.2 (Gadar 2)            | 170      | Action | 56
| 7.2 (Rocky & Rani)       | 168      | Comedy | 54
| 7.0 (OMG 2)              | 155      | Comedy | 41

now predict the genre of  "barbie" movie with IMDB_rating 7.4 and  duration 114 

Euclidean distance  formula  :  k=2  ==> 

d = sqrt((x1-x2)^2 + (y1 -y2)^2)  ----> (8-7.4)^2 + (160-114)^2 --->

"""
# SVM  :  support  vector  machine  ---->  distance  based  algorithm
"""
hyperplane : 

"""

# outlier  : 
""" 
ex : 

salary  

30000
35000
25000
45000
23000
250000

2 method  : 1. IQR 2. Z-score 

IQR = Q3 -Q1 

q3 = np.qualitle(df['salary])*0.75
q1 = np.qualitle(df['salary'])*0.25
IQR = q3 - q1

lower_limit = q1 -1.5*IQR  
upper_limit = q3 +1.5*IQR 

print(lower_limit,upper_limit)

condition : 
if df['salary'] < lower_limit or df['salary'] > upper_limit  : 
            print ("is outlier")

# clip  : 
df['salary'] = df['salary'].clip(lower_limit,upper_limit)

# z-score : from scipy  import stats  zscore 

"""
# Recursive Feature Elimination : 
"""
1.unnecessary  column remove from the dataset. 
2.give ne  rank  based on  performance /  importance  of  feature 
3.use in  overfiting 
4.help to improve  model  performance 
5.remove the   least important  feature 
6. repeat until  select feature remain 
"""

data =load_breast_cancer()

X= pd.DataFrame(
    data.data, 
    columns=data.feature_names
)
y = pd.Series(data.target)

# missing  value  : 
"""
print(X.isnull().sum())
""" 
# train test  split :
X_train,X_test,y_train,y_test = train_test_split(X,
                                                 y,
                                                 test_size=0.2,
                                                 random_state=0,
                                                 stratify=y)
# scaler : 
scaler = StandardScaler()
X_scale = scaler.fit_transform(X_train)
X_scale_test = scaler.transform(X_test)

# model : 
model = LogisticRegression(max_iter=1000)

# apply  recursive  feature  elimination :
ref_model =RFE(estimator=model,
                n_features_to_select=5)

X_train_scale_ref = ref_model.fit_transform(X_scale,y_train)
X_test_scale_ref = ref_model.transform(X_scale_test)

# final  model : 
final_model = LogisticRegression(max_iter=1000)
final_model.fit(X_train_scale_ref,y_train)

# predict : 
y_pred = final_model.predict(X_test_scale_ref)

# print features  selection  : 
select_features = X.columns[ref_model.support_]
print(select_features)

# rank  : 
result = pd.DataFrame({
    "features" : X.columns,
    "ranking" : ref_model.ranking_,
    "select_features" :ref_model.support_
})
print(result)

# accuracy  : 
acc =accuracy_score(y_test,y_pred) 
print(acc)

# HW : check the above the example  for  outlier  if  outlier then use  clip method and recalculate the  all  stpes and  print  the accuracy score .