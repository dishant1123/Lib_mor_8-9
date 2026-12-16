"""
Topics Covered:What is Machine Learning?DefinitionHow ML differs from traditional programmingThree categories of MLSupervised (labelled data)Unsupervised (unlabelled data)Reinforcement Learning (agent-based)ML workflow overviewData ? Preprocessing ? Modeling ? Evaluation ? DeploymentML in real-world applicationsBanking (credit scoring)E-commerce (recommendations)Manufacturing (predictive maintenance)

====================================================================== 

machine learning  : 
    ----> branch of AI  
    ----> it is a process of making a machine to learn from the data and make predictions on the unseen data. 

difference  : 
                    traditional prog           Machine learning      

                 normal  code input ->output    code -----> predict 
                rules + data ---> output        data +algorithm -----> output/predict   

machine  learning  types : 
1. supervised machine learning :  data  label 
    ex : 
        study_hrs    marks 
            2          30 
            3          40
            5          60  
    ex : 
        age  gender  yr_of_exp    salary       
        20      male        2        50000
        25      male        3        55000
        35      female      8        90000
    model  : 
        1. linear regression 
        2. multi linear  regression 
        
    classification  : data   classify   , 0,1 / spam ,not spam  
        ex : 
       age   class   ticket   children    survived/not sur 
        23   1       9000     0            survived  

    model  :    
        1.logistic regression
        2.KNN : k nearest neighbour
        3.decision tree
        4.random forest
        5.svm : support vector machine
        6.XG Boost 
 
2. unsupervised machine learning : unlabel data  ----> clustering ----> group 

    ex : 
    age   annual_income(rs)   spending_score(rs)
    26      400000                250000 
    30      800000                650000 

    model  : 
        1. Kmeans 
        2. DBSCAN 
        3. Dementional reduction  
        4. hirechical clustering  

3. reinforcement learning : pently   , rewards 

"""
