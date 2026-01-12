#from sklearn.linear_model import LogisticRegression
#from sklearn.model_selection import GridSearchCV
#from sklearn.datasets import make_classification
#import numpy as np
#
## Generate sample data
#X, y = make_classification(n_samples=3000, n_features=20, n_informative=15, n_classes=2, random_state=42)
#
## Create logistic regression model
#logreg = LogisticRegression()
#
## Define parameter grid
#param_grid = {'C': [0.1, 1, 10], 'solver': ['lbfgs', 'liblinear']}
#
## Perform grid search
#grid_search = GridSearchCV(logreg, param_grid, cv=5)
#grid_search.fit(X, y)
#
## Print results
#print("Tuned Logistic Regression Parameters:", grid_search.best_params_)
#print("Best score:", grid_search.best_score_)



#from sklearn.linear_model import LogisticRegression
#from sklearn.model_selection import GridSearchCV
#import numpy as np
#from sklearn.datasets import make_classification
#
#X,y=make_classification(n_samples=3000, n_features=20, n_informative=15, n_classes=2, random_state=42)
#
#c_space=np.logspace(-3,3,7)
#param_grid={'C':c_space}
#
#logreg=LogisticRegression()
#logreg_cv=GridSearchCV(logreg,param_grid,cv=5)
#logreg_cv.fit(X,y)
#print("Tuned Logistic Regression Parameters:",logreg_cv.best_params_)
#print("Best score:",logreg_cv.best_score_)




#import numpy as np
#from sklearn.datasets import make_classification
#X, y = make_classification(n_samples=3000, n_features=30, n_informative=25, n_classes=2, random_state=62)

#from scipy.stats import randint
#from sklearn.tree import DecisionTreeClassifier
#from sklearn.model_selection import RandomizedSearchCV
#
#param_dist = {"max_depth": [4, None],
#              "max_features": randint(1, 15),
#              "min_samples_leaf": randint(1, 15),
#              "criterion": ["gini", "entropy"]}
#tree = DecisionTreeClassifier()
#tree_cv = RandomizedSearchCV(tree, param_dist, cv=8)
#tree_cv.fit(X, y)
#print("Tuned Decision Tree Parameters:{}",format(tree_cv.best_params_))
#print("Best score:{}",format(tree_cv.best_score_))





#Binomial logistic regresstion

#
# from sklearn.datasets import load_breast_cancer
#
# from sklearn.linear_model import LogisticRegression
#
# from sklearn.model_selection import train_test_split
#
# from sklearn.metrics import accuracy_score
#

#
# X, y = load_breast_cancer(return_X_y=True)
#

#
# X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=23)
#

#
# clf = LogisticRegression(max_iter=10000, random_state=0)
#
# clf.fit(X_train, y_train)
#

#
# acc = accuracy_score(y_test, clf.predict(X_test)) * 100
#
# print(f"Logistic Regression model accuracy: {acc:.2f}%")




#from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score,f1_score,roc_curve,auc
#y_true = [0, 1, 0, 1, 0, 1, 0, 1]
#y_pred = [0, 0, 0, 1, 0, 1, 1, 1]#
#

#cm=confusion_matrix(y_true,y_pred)
#accuracy=accuracy_score(y_true,y_pred)
#precision=precision_score(y_true,y_pred)
#recall=recall_score(y_true,y_pred)
#f1=f1_score(y_true,y_pred)
#fpr,tpr,thresholds=roc_curve(y_true,y_pred)


#import matplotlib.pyplot as plt
#from sklearn.metrics import roc_curve, auc
#
## Step 1: Define data
#y_true = [0,1,1,0,1,0,0,1,1,0]
#y_pred = [1,1,0,0,1,1,0,1,1,0]
#
## Step 2: Compute ROC values
#fpr, tpr, thresholds = roc_curve(y_true, y_pred)
#roc_auc = auc(fpr, tpr)
#
## Step 3: Plot ROC curve
#plt.figure()
#plt.plot(
#    fpr,
#    tpr,
#    color='darkorange',
#    lw=2,
#    label='ROC curve (area = %10.2f)' % roc_auc
#)
#
#plt.plot([0,1], [0,1], color='navy', lw=2, linestyle='--')
#plt.xlim([0.0, 1.05])
#plt.ylim([0.0, 1.05])
#
#plt.xlabel('False Positive Rate')
#plt.ylabel('True Positive Rate')
#plt.title('Receiver Operating Characteristic-ROC')
#
#plt.legend(loc='lower right')
#plt.show()




