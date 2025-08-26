
# # from flask import Flask, render_template, request
# # import pandas as pd

# # app = Flask(__name__)
# # data = pd.read_csv('career_dataset.csv')

# # @app.route('/', methods=['GET', 'POST'])
# # def index():
# #     if request.method == 'POST':
# #         # Get form inputs
# #         education = request.form['education'].strip().lower()
# #         skills = request.form['skills'].strip().lower()
# #         interest = request.form['interest'].strip().lower()

# #         # Normalize dataset
# #         df = data.copy()
# #         df['Education'] = df['Education'].str.strip().str.lower()
# #         df['Skills'] = df['Skills'].str.strip().str.lower()
# #         df['Interests'] = df['Interests'].str.strip().str.lower()

# #         # Calculate match score for each row
# #         df['score'] = (
# #             (df['Education'] == education).astype(int) +
# #             (df['Skills'] == skills).astype(int) +
# #             (df['Interests'] == interest).astype(int)
# #         )

# #         # Get the best match
# #         top_match = df[df['score'] == df['score'].max()]

# #         if not top_match.empty:
# #             career = top_match.iloc[0]['Recommended_Career']
# #             courses = top_match.iloc[0]['Courses'] if 'Courses' in top_match.columns else "No courses available"
# #         else:
# #             career = "Could not determine a suitable career."
# #             courses = "Try refining your inputs."

# #         return render_template('result.html', career=career, courses=courses)

# #     # GET request - populate dropdowns
# #     education_options = data['Education'].dropna().unique()
# #     skill_options = data['Skills'].dropna().unique()
# #     interest_options = data['Interests'].dropna().unique()

# #     return render_template(
# #         'index.html',
# #         education_options=education_options,
# #         skill_options=skill_options,
# #         interest_options=interest_options
# #     )

# # if __name__ == '__main__':
# #     app.run(debug=True)


# # from flask import Flask, render_template, request
# # import pandas as pd

# # app = Flask(__name__)
# # # data = pd.read_csv('career_dataset.csv')
# # data = pd.read_csv('career_dataset.csv', encoding='ISO-8859-1')


# # @app.route('/', methods=['GET', 'POST'])
# # def index():
# #     if request.method == 'POST':
# #         education = request.form['education'].strip().lower()
# #         skills = request.form['skills'].strip().lower()
# #         interest = request.form['interest'].strip().lower()

# #         df = data.copy()
# #         df['Education'] = df['Education'].str.strip().str.lower()
# #         df['Skills'] = df['Skills'].str.strip().str.lower()
# #         df['Interests'] = df['Interests'].str.strip().str.lower()

# #         # Score partial matches (1 point each for matching education, skills, or interests)
# #         df['score'] = 0
# #         df['score'] += df['Education'].apply(lambda x: 1 if education in x else 0)
# #         df['score'] += df['Skills'].apply(lambda x: 1 if skills in x else 0)
# #         df['score'] += df['Interests'].apply(lambda x: 1 if interest in x else 0)

# #         # Sort and get top match(es)
# #         top_match = df[df['score'] == df['score'].max()]

# #         if not top_match.empty:
# #             career = top_match.iloc[0]['Recommended_Career']
# #             courses = top_match.iloc[0]['Courses'] if 'Courses' in top_match.columns else "No courses available"
# #         else:
# #             career = "Could not determine a suitable career."
# #             courses = "Try refining your inputs."

# #         return render_template('result.html', career=career, courses=courses)

# #     education_options = data['Education'].dropna().unique()
# #     skill_options = data['Skills'].dropna().unique()
# #     interest_options = data['Interests'].dropna().unique()

# #     return render_template(
# #         'index.html',
# #         education_options=education_options,
# #         skill_options=skill_options,
# #         interest_options=interest_options
# #     )

# # if __name__ == '__main__':
# #     app.run(debug=True)

# # 
# #####

# from flask import Flask, render_template, request
# import pandas as pd

# app = Flask(__name__)
# data = pd.read_csv('career_dataset.csv', encoding='ISO-8859-1')

# @app.route('/', methods=['GET', 'POST'])
# def index():
#     if request.method == 'POST':
#         # Get user input and normalize
#         education = request.form['education'].strip().lower()
#         skills = request.form['skills'].strip().lower()
#         interest = request.form['interest'].strip().lower()

#         df = data.copy()
#         df['Education'] = df['Education'].str.strip().str.lower()
#         df['Skills'] = df['Skills'].str.strip().str.lower()
#         df['Interests'] = df['Interests'].str.strip().str.lower()

#         # Find best match by Skills
#         skill_match = df[df['Skills'] == skills]
#         if not skill_match.empty:
#             career_by_skill = skill_match.iloc[0]['Recommended_Career']
#         else:
#             career_by_skill = "No strong career match found for the given skill."

#         # Find best match by Interests
#         interest_match = df[df['Interests'] == interest]
#         if not interest_match.empty:
#             career_by_interest = interest_match.iloc[0]['Recommended_Career']
#             courses = interest_match.iloc[0]['Courses'] if 'Courses' in interest_match.columns else "No courses available."
#         else:
#             career_by_interest = "No strong career match found for the given interest."
#             courses = "No courses available."

#         return render_template(
#             'result.html',
#             career_by_skill=career_by_skill,
#             career_by_interest=career_by_interest,
#             courses=courses
#         )
        


#     # Populate dropdowns
#     education_options = data['Education'].dropna().unique()
#     skill_options = data['Skills'].dropna().unique()
#     interest_options = data['Interests'].dropna().unique()

#     return render_template(
#         'index.html',
#         education_options=education_options,
#         skill_options=skill_options,
#         interest_options=interest_options
#     )
    
#     # ... your existing route for '/' and '/result' ...

# @app.route('/search', methods=['POST'])
# def search():
#     query = request.form['query'].strip().lower()

#     # Create a copy of the dataset and normalize columns
#     df = data.copy()
#     df['Skills'] = df['Skills'].astype(str).str.lower()
#     df['Interests'] = df['Interests'].astype(str).str.lower()
#     df['Recommended_Career'] = df['Recommended_Career'].astype(str).str.title()
#     df['Courses'] = df['Courses'].fillna('No courses available')

#     # Find rows that match query in Skills or Interests
#     skills_match = df[df['Skills'].str.contains(query, na=False)]
#     interests_match = df[df['Interests'].str.contains(query, na=False)]

#     # Remove duplicate career names
#     skills_recommendations = skills_match[['Recommended_Career']].drop_duplicates()
#     interests_recommendations = interests_match[['Recommended_Career', 'Courses']].drop_duplicates()

#     return render_template(
#         'search_results.html',
#         query=query,
#         skills_recommendations=skills_recommendations,
#         interests_recommendations=interests_recommendations
#     )


# if __name__ == '__main__':
#     app.run(debug=True)

from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)
data = pd.read_csv('career_dataset.csv', encoding='ISO-8859-1')

@app.route('/', methods=['GET', 'POST'])
def index():
    education_options = data['Education'].dropna().unique()
    # skill_options = data['Skills'].dropna().unique()
    skill_options = data['Skills'].fillna('NA').unique()

    # interest_options = data['Interests'].dropna().unique()
    interest_options = data['Interests'].fillna('NA').unique()

    if request.method == 'POST':
        education = request.form['education'].strip().lower()
        skills = request.form['skills'].strip().lower()
        interest = request.form['interest'].strip().lower()

        df = data.copy()
        df['Education'] = df['Education'].str.lower().str.strip()
        df['Skills'] = df['Skills'].str.lower().str.strip()
        df['Interests'] = df['Interests'].str.lower().str.strip()

        skill_match = df[df['Skills'].str.contains(skills, na=False)]
        interest_match = df[df['Interests'].str.contains(interest, na=False)]

        skill_career = skill_match.iloc[0]['Recommended_Career'] if not skill_match.empty else "Not found"
        interest_career = interest_match.iloc[0]['Recommended_Career'] if not interest_match.empty else "Not found"
        interest_courses = interest_match.iloc[0]['Courses'] if not interest_match.empty and 'Courses' in interest_match.columns else "No courses available"

        return render_template('result.html',
                               skill_career=skill_career,
                               interest_career=interest_career,
                               interest_courses=interest_courses)

    return render_template('index.html',
                           education_options=education_options,
                           skill_options=skill_options,
                           interest_options=interest_options)

@app.route('/search', methods=['POST'])
def search():
    query = request.form['search_query'].strip().lower()
    
    df = data.copy()
    df['Skills'] = df['Skills'].str.lower().str.strip()
    df['Interests'] = df['Interests'].str.lower().str.strip()

    skill_match = df[df['Skills'].str.contains(query, na=False)]
    interest_match = df[df['Interests'].str.contains(query, na=False)]

    skill_career = skill_match.iloc[0]['Recommended_Career'] if not skill_match.empty else "Not found"
    interest_career = interest_match.iloc[0]['Recommended_Career'] if not interest_match.empty else "Not found"
    interest_courses = interest_match.iloc[0]['Courses'] if not interest_match.empty and 'Courses' in interest_match.columns else "No courses available"

    return render_template('result.html',
                           skill_career=skill_career,
                           interest_career=interest_career,
                           interest_courses=interest_courses)

if __name__ == '__main__':
    app.run(debug=True)
