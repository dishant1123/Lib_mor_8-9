import  pandas as pd  
import  matplotlib.pyplot  as plt  
import  seaborn as sns


df= pd.read_csv("Stats/insurance (1).csv")
print(df.head())

result = df.corr(numeric_only=True,method="kendall")

sns.heatmap(result, 
            annot=True, 
            cmap='coolwarm')

plt.title("heatmap - insurance")
plt.show()