import pandas as pd
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

def load_data(file_path='features.csv'):

    data = pd.read_csv(file_path)
    
    X = data[['Depth', 'Quantifier', 'SurroundingOperator']]
    y = data['VariableType'] 
    X = pd.get_dummies(X)
    
    return X, y

def train_and_evaluate_models(X, y):

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    logistic_model = LogisticRegression(max_iter=1000)
    decision_tree_model = DecisionTreeClassifier()
    random_forest_model = RandomForestClassifier(n_estimators=100, random_state=42)
    gradient_boosting_model = GradientBoostingClassifier(n_estimators=100, random_state=42)

    logistic_model.fit(X_train, y_train)
    decision_tree_model.fit(X_train, y_train)
    random_forest_model.fit(X_train, y_train)
    gradient_boosting_model.fit(X_train, y_train)

    logistic_cv_scores = cross_val_score(logistic_model, X_train, y_train, cv=5)
    decision_tree_cv_scores = cross_val_score(decision_tree_model, X_train, y_train, cv=5)
    random_forest_cv_scores = cross_val_score(random_forest_model, X_train, y_train, cv=5)
    gradient_boosting_cv_scores = cross_val_score(gradient_boosting_model, X_train, y_train, cv=5)

    print("Cross-Validation Scores:")
    print("Logistic Regression:", logistic_cv_scores)
    print("Decision Tree:", decision_tree_cv_scores)
    print("Random Forest:", random_forest_cv_scores)
    print("Gradient Boosting:", gradient_boosting_cv_scores)

    logistic_pred = logistic_model.predict(X_test)
    decision_tree_pred = decision_tree_model.predict(X_test)
    random_forest_pred = random_forest_model.predict(X_test)
    gradient_boosting_pred = gradient_boosting_model.predict(X_test)

    for model_name, pred in zip(
        ['Logistic Regression', 'Decision Tree', 'Random Forest', 'Gradient Boosting'], 
        [logistic_pred, decision_tree_pred, random_forest_pred, gradient_boosting_pred]
    ):
        print(f"\n{model_name} Performance:")
        print("Accuracy:", accuracy_score(y_test, pred))
        print("Precision:", precision_score(y_test, pred, average='macro'))
        print("Recall:", recall_score(y_test, pred, average='macro'))
        print("F1 Score:", f1_score(y_test, pred, average='macro'))

if __name__ == "__main__":
    X, y = load_data()
    train_and_evaluate_models(X, y)
