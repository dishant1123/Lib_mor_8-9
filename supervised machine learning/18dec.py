import  pandas as  pd 
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder 

# read 
# check  missing values 
# fillna  -----> missing value   
# 3 encoding  : 
"""
1) label encoding
2) one hot encoding
3) ordinal encoding
"""

df=pd.read_csv("supervised machine learning/Employee_Data.csv")
# print(df)

# info ,describe : 

# print(df.info())
# print(df.describe())
# print(df.isnull().sum())

# using fillna  : age  ,experience ,salary  ---> 
df['Age'] =df['Age'].fillna(df['Age'].mean()).astype(int)
df['Experience'] =df['Experience'].fillna(df['Experience'].median()).astype(int)
df['Salary'] =df['Salary'].fillna(df['Salary'].mean()).astype(int) 
df['Department'] =df['Department'].fillna(df['Department'].mode()[0])
df['Education'] =df['Education'].fillna(df['Education'].mode()[0])
df['City'] =df['City'].fillna("Unknown")

# ordinal encoding  : 
df['Education'] =df['Education'].map({"School":0,'Graduate':1,'Postgraduate':2,'PhD':3})

# one hot encoding  : using pd.get_dummies() ----->department ,city 
df =pd.get_dummies(df,
                   columns=['Department','City'],
                   dtype=int)

# label encoding  : 
le =LabelEncoder()
df['Attrition'] =le.fit_transform(df['Attrition'])
print(df.head())

df.to_csv("clean_emp_data.csv",index=False)

"""
ex for  pd.get_dummies()  :
id    name   salary   city 
1     badal  99000    delhi 
2     rahul  88000    mumbai
3     yaksh  98500    junagath 
4     heena  105000   kerala 

id    name   salary     city      delhi   mumbai   junagath   kerala 
1     badal  99000              1         0         0         0   
2     rahul  88000              0         1         0         0 
3     yaksh  98500              0         0         1         0 
4     heena  105000             0         0         0         1

"""
"""
Task 1 - Missing Value Handling

1. Load the CSV file using Pandas.
2. Check missing values using isnull().sum().
3. Display rows containing missing values.
4. Find the percentage of missing values.
5. Remove missing values using dropna().

Task 2 - Using fillna()

1. Fill missing Age using mean.
2. Fill missing Annual_Spend_INR using median.
3. Fill missing Gender using mode.
4. Fill missing City using mode.
5. Fill missing Product_Rating using mean.

Task 3 - Encoding

Encoding	Column	Practice
Label Encoding	Gender	Female / Male
One-Hot Encoding	City	Ahmedabad, Surat, Rajkot, Vadodara
Ordinal Encoding	Membership_Level	Bronze, Silver, Gold, Platinum
Label Encoding	Repeat_Customer	Yes / No
"""