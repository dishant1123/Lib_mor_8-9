"""
SESSION 4 - Data Preprocessing (Part 2: Scaling, Selection, Outliers)Topics Covered:Feature scalingStandardScalerMinMaxScalerWhen scaling is requiredDistance-based models (KNN, SVM)Feature selectionCorrelation-basedRFE (Recursive Feature Elimination)Tree-based feature importanceOutlier detection & handlingIQRZ-scorePractical lab:Scaling + selection + cleaning pipeline
"""
# scaling  :  why require scaling. 

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler

df =pd.DataFrame({
    'bedrooms' : [1,2,3,4,5,6] ,
    "price" : [2000000,4000000,6000000,8000000,10000000,12000000]
})

# scaler : 
scaler = StandardScaler()  #-----   (x - mean / std deviation)
scaled_df = scaler.fit_transform(df)

print(scaled_df)
