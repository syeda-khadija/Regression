import pandas as p
import matplotlib.pyplot as map
from sklearn.linear_model import LinearRegression


mydata = p.read_csv("Salary_dataset.csv")
X =mydata[["YearsExperience"]]
Y =mydata[["Salary"]]

# Null hatanay k liya
X = X.dropna()
Y = Y.loc[X.index]

model =LinearRegression()
model.fit(X,Y)
# y =mx+b
print(f"m value ={model.coef_[0]}")
print(f"b value ={model.intercept_}")

experience =float(input("Enter YearsExperience :"))
predict_value =model.predict([[experience]])

print(f"on {experience} this experience year \nsalary will be{predict_value[0]:.2f}")