import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import pickle

data = {
    'last1': [1,1,1,2,2,2,3,3,3,1,2,3,1,2,3,2,1,3,2,1],
    'last2': [1,2,3,1,2,3,1,2,3,2,3,1,3,1,2,2,1,3,2,1],
    'last3': [2,2,2,3,3,3,1,1,1,1,2,3,3,2,1,2,1,3,2,1],
    'next':  [1,2,1,2,3,2,3,3,2,1,2,3,1,2,1,2,1,3,2,1]
}

df = pd.DataFrame(data)
X = df[['last1','last2','last3']]
y = df['next']

model = DecisionTreeClassifier(random_state=42)
model.fit(X, y)

with open('model.pkl','wb') as f:
    pickle.dump(model, f)

print('Model trained and saved to model.pkl')
