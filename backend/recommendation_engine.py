
# AI Career Recommendation Engine

SKILL_RECOMMENDATIONS = {

    "Python": {
        "course": "Python for Beginners",
        "platform": "Coursera",
        "action": "Practice Python programming and build small projects."
    },

    "Java": {
        "course": "Java Programming",
        "platform": "Udemy",
        "action": "Learn Java fundamentals and object-oriented programming."
    },

    "JavaScript": {
        "course": "JavaScript Fundamentals",
        "platform": "freeCodeCamp",
        "action": "Practice JavaScript and build interactive web pages."
    },

    "SQL": {
        "course": "SQL for Data Analysis",
        "platform": "Coursera",
        "action": "Practice database queries and data management."
    },

    "HTML": {
        "course": "HTML Fundamentals",
        "platform": "freeCodeCamp",
        "action": "Learn HTML and create structured web pages."
    },

    "CSS": {
        "course": "Responsive Web Design",
        "platform": "freeCodeCamp",
        "action": "Practice layouts, styling and responsive design."
    },

    "React": {
        "course": "React Basics",
        "platform": "Coursera",
        "action": "Build reusable components and React applications."
    },

    "Flask": {
        "course": "Python Flask Web Development",
        "platform": "Udemy",
        "action": "Build backend applications using Flask."
    },

    "Django": {
        "course": "Django Web Development",
        "platform": "Coursera",
        "action": "Learn Django models, views and web application development."
    },

    "Machine Learning": {
        "course": "Machine Learning Specialization",
        "platform": "Coursera",
        "action": "Study machine learning algorithms and practical projects."
    },

    "Deep Learning": {
        "course": "Deep Learning Fundamentals",
        "platform": "Coursera",
        "action": "Learn neural networks and deep learning concepts."
    },

    "Artificial Intelligence": {
        "course": "AI Fundamentals",
        "platform": "Coursera",
        "action": "Understand AI concepts and practical applications."
    },

    "Natural Language Processing": {
        "course": "Natural Language Processing",
        "platform": "Coursera",
        "action": "Learn text processing and NLP techniques."
    },

    "Data Analysis": {
        "course": "Data Analysis with Python",
        "platform": "freeCodeCamp",
        "action": "Practice data cleaning, analysis and visualization."
    },

    "Data Science": {
        "course": "Data Science Fundamentals",
        "platform": "Coursera",
        "action": "Learn statistics, Python and data science workflows."
    },

    "Pandas": {
        "course": "Data Analysis with Pandas",
        "platform": "Kaggle",
        "action": "Practice data manipulation using Pandas."
    },

    "NumPy": {
        "course": "NumPy Fundamentals",
        "platform": "Kaggle",
        "action": "Learn numerical computing with NumPy."
    },

    "Scikit-learn": {
        "course": "Machine Learning with Scikit-learn",
        "platform": "Kaggle",
        "action": "Build and evaluate machine learning models."
    },

    "TensorFlow": {
        "course": "TensorFlow Developer Learning",
        "platform": "Coursera",
        "action": "Practice building neural networks using TensorFlow."
    },

    "PyTorch": {
        "course": "Deep Learning with PyTorch",
        "platform": "Coursera",
        "action": "Build deep learning models using PyTorch."
    },

    "Excel": {
        "course": "Excel Skills for Business",
        "platform": "Coursera",
        "action": "Practice formulas, tables and data analysis."
    },

    "Power BI": {
        "course": "Power BI Data Visualization",
        "platform": "Microsoft Learn",
        "action": "Create interactive dashboards and reports."
    },

    "Tableau": {
        "course": "Tableau Fundamentals",
        "platform": "Coursera",
        "action": "Practice data visualization and dashboards."
    },

    "Git": {
        "course": "Git Version Control",
        "platform": "Coursera",
        "action": "Learn version control and collaboration."
    },

    "GitHub": {
        "course": "GitHub Skills",
        "platform": "GitHub",
        "action": "Practice repositories, commits and collaboration."
    },

    "Docker": {
        "course": "Docker Fundamentals",
        "platform": "Docker",
        "action": "Learn containers and application deployment."
    },

    "AWS": {
        "course": "AWS Cloud Practitioner",
        "platform": "AWS Skill Builder",
        "action": "Learn cloud computing and AWS services."
    },

    "Communication": {
        "course": "Communication Skills",
        "platform": "Coursera",
        "action": "Improve professional and workplace communication."
    },

    "Problem Solving": {
        "course": "Problem Solving Skills",
        "platform": "Coursera",
        "action": "Practice analytical thinking and problem solving."
    },

    "Teamwork": {
        "course": "Teamwork Skills",
        "platform": "Coursera",
        "action": "Improve collaboration and team communication."
    },

    "Project Management": {
        "course": "Project Management Basics",
        "platform": "Coursera",
        "action": "Learn project planning and management."
    }
}


def generate_recommendations(missing_skills):

    recommendations = []

    for skill in missing_skills:

        recommendation = SKILL_RECOMMENDATIONS.get(skill)

        if recommendation:

            recommendations.append({
                "skill": skill,
                "course": recommendation["course"],
                "platform": recommendation["platform"],
                "action": recommendation["action"]
            })

    return recommendations
