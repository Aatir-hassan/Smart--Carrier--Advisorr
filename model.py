# model.py
import pandas as pd
from sklearn.ensemble import RandomForestClassifier 
from sklearn.preprocessing import LabelEncoder 

# Sample dataset
data = {
    'Education': ['Engineering', 'Commerce', 'Arts', 'Engineering', 'Science'],
    'Skill': ['Python', 'Accounting', 'Writing', 'Java', 'Research'],
    'Interest': ['AI', 'Finance', 'Media', 'Software', 'Biotech'],
    'Career': ['Data Scientist', 'Accountant', 'Journalist', 'Software Developer', 'Biotech Analyst']
}

df = pd.DataFrame(data)

le = LabelEncoder()
df['Education'] = le.fit_transform(df['Education'])
df['Skill'] = le.fit_transform(df['Skill'])
df['Interest'] = le.fit_transform(df['Interest'])
df['Career_Label'] = le.fit_transform(df['Career'])

X = df[['Education', 'Skill', 'Interest']]
y = df['Career_Label']

model = RandomForestClassifier()
model.fit(X, y)

career_map = dict(zip(df['Career_Label'], df['Career']))

# def predict_career(education, skill, interest):
#     try:
#         e = le.transform([education])[0]
#         s = le.transform([skill])[0]
#         i = le.transform([interest])[0]
#         pred = model.predict([[e, s, i]])[0]
#         return career_map[pred]
#     except Exception as e:
#         return "Unknown - Check input"
def predict_top_careers(education, skill, interest, top_n=2):
    try:
        e = le.transform([education])[0]
        s = le.transform([skill])[0]
        i = le.transform([interest])[0]
        probs = model.predict_proba([[e, s, i]])[0]
        top_indices = probs.argsort()[-top_n:][::-1]
        results = [(career_map[idx], round(probs[idx], 2)) for idx in top_indices]
        return results
    except Exception as ex:
        return [("Unknown", 0.0)]
