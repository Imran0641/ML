#import os#
#
#def create_file(filename):#
#    try:#
#        with open(filename, 'w')# as f:
#            f.write('Hello World#\n')
#        print("File " + filename# + " created successfully.")
#    except IOError:#
#        print("Error: could not #create file " + filename)
#
#def read_file(filename):#
#    try:#
#        with open(filename, 'r')# as f:
#            contents = f.read()#
#            print(contents)#
#    except IOError:#
#        print("Error: could not #read file " + filename)
#
#def append_file(filename, text):#
#    try:#
#        with open(filename, 'a')# as f:
#            f.write(text)#
#        print("Text appended to #file " + filename + " successfully.")
#    except IOError:#
#        print("Error: could not #append to file " + filename)
#
#def rename_file(filename, new_fi#lename):
#    try:#
#        os.rename(filename, new_#filename)
#        print("File " + filename# + " renamed to " + new_filename + " successfully.")
#    except IOError:#
#        print("Error: could not #rename file " + filename)
#
#def delete_file(filename):#
#    try:#
#        os.remove(filename)#
#        print("File " + filename# + " deleted successfully.")
#    except IOError:#
#        print("Error: could not #delete file " + filename)
#
#if __name__ == "__main__":#
#    filename = "example.txt"#
#    new_filename = "new_example.#txt"

    #create_file(filename)
    #read_file(filename)
    #append_file(filename, "Extra line\n")
    #read_file(filename)
    #rename_file(filename, new_filename)
    #read_file(new_filename)
    #delete_file(new_filename)




#
#import math
#print("the value opf log 2 with base 3 is:",end="")
#print(math.log(2,3))
#print("The value of log 2 of 16 is:",end="")
#print(math.log2(16))
#print("The value of log 10 of 10000 is:",end="")
#print(math.log10(10000))

#
## importing the csv module
#import csv
#
## my data rows as dictionary objects
#mydict = [
#    {'branch': 'COE', 'cgpa': '9.0', 'name': 'Nikhil', 'year': '2'},
#    {'branch': 'COE', 'cgpa': '9.1', 'name': 'Sanchit', 'year': '2'},
#    {'branch': 'IT', 'cgpa': '9.3', 'name': 'Aditya', 'year': '2'},
#    {'branch': 'SE', 'cgpa': '9.5', 'name': 'Sagar', 'year': '1'},
#    {'branch': 'MCE', 'cgpa': '7.8', 'name': 'Prateek', 'year': '3'},
#    {'branch': 'EP', 'cgpa': '9.1', 'name': 'Sahil', 'year': '2'}
#]
#
## field names
#fields = ['name', 'branch', 'year', 'cgpa']
#
## name of csv file
#filename = "university_records.csv"
#
## writing to csv file
#with open(filename, 'w', newline='') as csvfile:
#    # creating a csv dict writer object
#    writer = csv.DictWriter(csvfile, fieldnames=fields)
#
#    # writing headers (field names)
#    writer.writeheader()
#
#    # writing data rows
#    writer.writerows(mydict)


#
#
#import math
#a=math.pi/6
#print("the value of sine of pie is :",end="")
#print(math.sin(a))
#print("the value of cos of pie is :",end="")
#print(math.cos(a))
#print("the value of tan of pie is :",end="")
#print(math.tan(a))
#
#





#
#import pandas as pd
#
#df = pd.read_csv('data.csv')   # corrected extension
#print(df.to_string())
#
#
#import numpy as np
#import time
#SIZE=100000
#L1=range(SIZE)
#L2=range(SIZE)
#A1=np.arange(SIZE)
#A2=np.arange(SIZE)
#start=time.time()
#result=[(x,y) for x,y in zip(L1,L2)]
#print((time.time()-start)*1000)
#start=time.time()
#result=A1+A2
#print((time.time()-start)*1000)
#



# import pandas as pd
# import numpy as np
# dict={'First score':[100,90,np.nan,95],
    #   'Second score':[30,45,56,np.nan],
    #   'Third score':[np.nan,40,80,98] 
    #   }
# df=pd.DataFrame(dict)
## print(df.isnull())
#
#
#import pandas as pd 
#dict={'name':["aparna","pankaj","sudhir"]}
#
#




#import numpy as np
#import pandas as pd
#import matplotlib.pyplot as plt
#
## Load CSV files (make sure they exist in the same folder)
#df1 = pd.read_csv('df1.csv', index_col=0)
#df2 = pd.read_csv('df2.csv')
#
## Inspect the data
#print(df1.head())
#print(df2.info())
#
## Plot as bar chart (only numeric columns will be plotted)
#df2.plot.bar()
#df1.plot.pie()
#df1.plot(style=['-', '--', '-.', ':'], title='Line Plot with Different Styles', xlabel='Index', ylabel='Values', grid=True)
## Show the plot
#plt.show()




#import matplotlib.pyplot as plt
#
## Data for the pie chart
#labels = ['Pirates', 'Imru', 'Mamba', 'Muzzu']
#sizes = [25, 30, 20, 25]   # percentages
#colors = ['red', 'white', 'blue', 'springgreen']
#explode = (0, 0.1, 0, 0)   # "explode" the 2nd slice (Bananas)
#
## Create the pie chart
#plt.pie(
#    sizes,
#    labels=labels,
#    colors=colors,
#    explode=explode,
#    autopct='%1.1f%%',   # show percentages
#    shadow=True,
#    startangle=140
#)
##
##plt.title("Fruit Distribution")
##plt.axis('equal')  # Equal aspect ratio ensures the pie is a circle
##plt.show()
##
#
#
#
#import pandas as pd
#import numpy as np
#import matplotlib.pyplot as plt
#import seaborn as sns
#import warnings as wr
#wr.filterwarnings('ignore')
#
#df = pd.read_csv('WineQT.csv')
#print(df.head())
#
#df.shape
#
#df.info()
#
#df.describe().T
#
#df.columns.tolist()
#quality_counts = df['quality'].value_counts()
#
#plt.figure(figsize=(8, 6))
#plt.bar(quality_counts.index, quality_counts, color='deeppink')
#plt.title('Count Plot of Quality')
#plt.xlabel('Quality')
#plt.ylabel('Count')
#plt.show()
#
#sns.set_style("darkgrid")
#
#numerical_columns = df.select_dtypes(include=["int64", "float64"]).columns
#
##plt.figure(figsize=(14, len(numerical_columns) * 3))
##for idx, feature in enumerate(numerical_columns, 1):
##    plt.subplot(len(numerical_columns), 2, idx)
##    sns.histplot(df[feature], kde=True)
##    plt.title(f"{feature} | Skewness: {round(df[feature].skew(), 2)}")
##import matplotlib.pyplot as plt
##
##plt.plot([1, 2, 3], [4, 5, 6])
##plt.show(block=False)
##plt.tight_layout()
##plt.show()
##sns.set_style("darkgrid")
##numerical_columns = df.select_dtypes(include=["int64", "float64"]).columns
##plt.figure(figsize=(14, len(numerical_columns) * 3))
##for idx, feature in enumerate(numerical_columns, 1):
##    plt.subplot(len(numerical_columns), 2, idx)
##    sns.histplot(df[feature], kde=True)
##    plt.title(f"{feature} | Skewness: {round(df[feature].skew(), 2)}")
##plt.tight_layout()
##plt.show()
##
##
##
##plt.figure(figsize=(10, 8))
##sns.swarmplot(x="quality", y="alcohol", data=df, palette='viridis')
##plt.title('Swarm Plot for Quality and Alcohol')
##plt.xlabel('Quality')
##plt.ylabel('Alcohol')
##plt.show()
#
#
##sns.set_palette("Pastel1")
##plt.figure(figsize=(10, 6))
##sns.pairplot(df)
##plt.suptitle('Pair Plot for DataFrame')
##plt.show()
#
#
#
#df['quality'] = df['quality'].astype(str)  
#plt.figure(figsize=(10, 18))
#sns.boxplot(x='quality', y='alcohol', data=df)
#plt.title('Violin Plot for Quality and Alcohol')
#plt.xlabel('Quality')
#plt.ylabel('Alcohol')
#plt.show()
#
#
#
#
#
#plt.figure(figsize=(15, 19))
#sns.heatmap(df.corr(), annot=True, fmt='.2f', cmap='Pastel2', linewidths=2)
#plt.title('Correlation Heatmap')
#plt.show()
#
#
#
#

#
#
#
#import numpy as np
#import matplotlib.pyplot as plt
#
## Generate random dataset
#np.random.seed(42)  # for reproducibility
#X = 2 * np.random.rand(100, 1)   # 100 random points between 0 and 2
#y = 4 + 3 * X + np.random.randn(100, 1)  # linear relation with noise
#
## Add bias term (column of ones)
#X_b = np.c_[np.ones((100, 1)), X]
#
## Normal Equation: θ = (X^T * X)^(-1) * X^T * y
#theta_best = np.linalg.inv(X_b.T.dot(X_b)).dot(X_b.T).dot(y)
#
#print("Intercept:", theta_best[0][0])
#print("Slope:", theta_best[1][0])
#
## Predictions
#X_new = np.array([[0], [2]])
#X_new_b = np.c_[np.ones((2, 1)), X_new]
#y_predict = X_new_b.dot(theta_best)
#
## Plot
#plt.scatter(X, y, color="blue", label="Data points")
#plt.plot(X_new, y_predict, "r-", linewidth=2, label="Best fit line")
#plt.legend()
#plt.show()





#from sklearn.model_selection import train_test_split
#from sklearn.datasets import load_digits
#from sklearn.linear_model import LogisticRegression
#from sklearn import metrics
#digits = load_digits()
## ...
#X = digits.data
#y = digits.target
#X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.4, random_state=1)
#reg = LogisticRegression(max_iter=10000, random_state=0)
#reg.fit(X_train, y_train)
#y_pred = reg.predict(X_test)
#print(f"Logistic Regression model accuracy: {metrics.accuracy_score(y_test, y_pred) * 100:.2f}%")
#


#import pandas as pd
#import matplotlib.pyplot as plt
#import seaborn as sns
#import sklearn
#import warnings
#
#from sklearn.preprocessing import LabelEncoder
#from sklearn.impute import KNNImputer
#from sklearn.model_selection import train_test_split
#from sklearn.preprocessing import StandardScaler
#from sklearn.metrics import f1_score
#from sklearn.ensemble import RandomForestRegressor
#from sklearn.ensemble import RandomForestRegressor
#from sklearn.model_selection import cross_val_score
#
#warnings.filterwarnings('ignore')
#
#df= pd.read_csv('Position_Salaries.csv')
#print(df)
#
#df.info()
#
#X = df.iloc[:,1:2].values
#y = df.iloc[:,2].values
#
#import pandas as pd
#from sklearn.ensemble import RandomForestRegressor
#from sklearn.preprocessing import LabelEncoder
#
#label_encoder = LabelEncoder()
#x_categorical = df.select_dtypes(include=['object']).apply(label_encoder.fit_transform)
#x_numerical = df.select_dtypes(exclude=['object']).values
#x = pd.concat([pd.DataFrame(x_numerical), x_categorical], axis=1).values
#
#regressor = RandomForestRegressor(n_estimators=10, random_state=0, oob_score=True)
#
#regressor.fit(x, y)
#
#from sklearn.metrics import mean_squared_error, r2_score
#
#oob_score = regressor.oob_score_
#print(f'Out-of-Bag Score: {oob_score}')
#
#predictions = regressor.predict(x)
#
#mse = mean_squared_error(y, predictions)
#print(f'Mean Squared Error: {mse}')
#
#r2 = r2_score(y, predictions)
#print(f'R-squared: {r2}')
#
#import numpy as np
#   
#X_grid = np.arange(min(X[:, 0]), max(X[:, 0]), 0.01)  # Only the first feature
#X_grid = X_grid.reshape(-1, 1)
#X_grid = np.hstack((X_grid, np.zeros((X_grid.shape[0], 2))))  # Pad with zeros
#
#plt.scatter(X[:, 0], y, color='blue', label="Actual Data")
#plt.plot(X_grid[:, 0], regressor.predict(X_grid), color='green', label="Random Forest Prediction")  
#plt.title("Random Forest Regression Results")
#plt.xlabel('Position Level')
#plt.ylabel('Salary')
#plt.legend()
#plt.show()
#
#from sklearn.tree import plot_tree
#import matplotlib.pyplot as plt
#
#tree_to_plot = regressor.estimators_[0]
#
#plt.figure(figsize=(20, 10))
#plot_tree(tree_to_plot, feature_names=df.columns.tolist(), filled=True, rounded=True, fontsize=10)
#plt.title("Decision Tree from Random Forest")
#plt.show()




#
#
#
#
#
#
#
#from sklearn.datasets import load_breast_cancer
#import matplotlib.pyplot as plt
#from sklearn.inspection import DecisionBoundaryDisplay
#from sklearn.svm import SVC
#
#cancer = load_breast_cancer()
#X = cancer.data[:, :2]
#y = cancer.target
#
#svm = SVC(kernel="linear", C=1)
#svm.fit(X, y)
#
#DecisionBoundaryDisplay.from_estimator(
#    svm,
#    X,
#    response_method="predict",
#    alpha=0.8,
#    cmap="viridis",  # fresh colormap
#    xlabel=cancer.feature_names[0],
#    ylabel=cancer.feature_names[1],
#)
#
#plt.scatter(X[:, 0], X[:, 1], c=y, s=20, cmap='viridis', edgecolors="k")
#plt.title(f"Breast Cancer SVM Decision Boundary — {cancer.feature_names[0]} vs {cancer.feature_names[1]}")
#plt.show()
#
#




#import math
#import random
#import pandas as pd
#import numpy as np
#
#def encode_class(mydata):
#    classes = []
#    for i in range(len(mydata)):
#        if mydata[i][-1] not in classes:
#            classes.append(mydata[i][-1])
#        for i in range(len(classes)):
#            for j in range(len(mydata)):
#                if mydata[j][-1] == classes[i]:
#                    mydata[j][-1] = i
#    return mydata
#
#def splitting(mydata, ratio):
#    train_num = int(len(mydata) * ratio)
#    train = []
#    test = list(mydata)
#
#    while len(train) < train_num:
#        index = random.randrange(len(test))
#        train.append(test.pop(index))
#    return train, test
#
#def groupUnderClass(mydata):
#    data_dict = {}
#    for i in range(len(mydata)):
#        if mydata[i][-1] not in data_dict:
#            data_dict[mydata[i][-1]] = []
#        data_dict[mydata[i][-1]].append(mydata[i])
#    return data_dict
#
#def MeanAndStdDev(numbers):
#    avg = np.mean(numbers)
#    stddev = np.std(numbers)
#    return avg, stddev
#
#def MeanAndStdDevForClass(mydata):
#    info = {}
#    data_dict = groupUnderClass(mydata)
#    for classValue, instances in data_dict.items():
#        info[classValue] = [MeanAndStdDev(attribute) for attribute in zip(*instances)]
#    return info
#
#def calculateGaussianProbability(x, mean, stdev):
#    epsilon = 1e-10
#    expo = math.exp(-(math.pow(x - mean, 2) / (2 * math.pow(stdev + epsilon, 2))))
#    return (1 / (math.sqrt(2 * math.pi) * (stdev + epsilon))) * expo
#
#def calculateClassProbabilities(info, test):
#    probabilities = {}
#    for classValue, classSummaries in info.items():
#        probabilities[classValue] = 1
#        for i in range(len(classSummaries)):
#            mean, std_dev = classSummaries[i]
#            x = test[i]
#            probabilities[classValue] *= calculateGaussianProbability(x, mean, std_dev)
#    return probabilities
#
#def predict(info, test):
#    probabilities = calculateClassProbabilities(info, test)
#    bestLabel = max(probabilities, key=probabilities.get)
#    return bestLabel
#
#def getPredictions(info, test):
#    predictions = [predict(info, instance) for instance in test]
#    return predictions
#
#def accuracy_rate(test, predictions):
#    correct = sum(1 for i in range(len(test)) if test[i][-1] == predictions[i])
#    return (correct / float(len(test))) * 100.0
#
#filename = 'diabetes.csv'
#df = pd.read_csv(filename)
#mydata = df.values.tolist()
#mydata = encode_class(mydata)
#for i in range(len(mydata)):
#    for j in range(len(mydata[i]) - 1):
#        mydata[i][j] = float(mydata[i][j])
#
#ratio = 0.7
#train_data, test_data = splitting(mydata, ratio)
#print('Total number of examples:', len(mydata))
#print('Training examples:', len(train_data))
#print('Test examples:', len(test_data))
#
#info = MeanAndStdDevForClass(train_data)
#predictions = getPredictions(info, test_data)
#accuracy = accuracy_rate(test_data, predictions)
#print('Accuracy of the model:', accuracy)
#




#
#from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
#y_true = [row[-1] for row in test_data]
#y_pred = predictions
#cm = confusion_matrix(y_true, y_pred)
#disp = ConfusionMatrixDisplay(confusion_matrix=cm)
#disp.plot(cmap='Reds')
#
#import matplotlib.pyplot as plt
#from sklearn.metrics import precision_score, recall_score, f1_score
#actual = [0, 1, 1, 0, 1, 0, 1, 1]
#predicted = [0, 1, 0, 0, 1, 0, 1, 0]
#precision = precision_score(actual, predicted)
#recall = recall_score(actual, predicted)
#f1 = f1_score(actual, predicted)
#metrics = ['Precision', 'Recall', 'F1 Score']
#values = [precision, recall, f1]
#plt.figure(figsize=(6, 4))
#plt.bar(metrics, values, color=['black', 'springgreen', 'deepskyblue'])
#plt.ylim(0, 1)
#plt.title('Precision, Recall, and F1 Score')
#plt.ylabel('Score')
#for i, v in enumerate(values):
#    plt.text(i, v + 0.02, f"{v:.2f}", ha='center', fontweight='bold')
#plt.show()
