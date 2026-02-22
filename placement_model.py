import pandas as pd
import joblib
data = {
    "CGPA":[5,6,7,8,9,4,6.5,8.5],
    "Aptitude":[40,50,60,70,80,30,65,75],
    "Placed":[0,0,1,1,1,0,1,1]
}
df = pd.DataFrame(data)
print(df)
x = df[["CGPA","Aptitude"]]
y = df["Placed"]
from sklearn.linear_model import LogisticRegression
model = LogisticRegression()
model.fit(x,y)
joblib.dump(model,"placement.pkl")
print("Model saved Successfully")