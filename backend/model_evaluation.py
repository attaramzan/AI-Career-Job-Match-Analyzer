
import sys
import os

from sklearn.metrics import (
    precision_score,
    recall_score,
    f1_score,
    accuracy_score,
    confusion_matrix,
    classification_report
)

sys.path.insert(
    0,
    os.path.dirname(os.path.abspath(__file__))
)

from skill_extractor import (
    extract_skills,
    load_skill_dictionary
)


TEST_CASES = [
    {
        "text": "Python developer with SQL and Flask experience",
        "expected": ["Python", "SQL", "Flask"]
    },
    {
        "text": "Machine Learning, Deep Learning and TensorFlow",
        "expected": [
            "Machine Learning",
            "Deep Learning",
            "TensorFlow"
        ]
    },
    {
        "text": "Manage musical staff and supervise correctional procedures",
        "expected": [
            "manage musical staff",
            "supervise correctional procedures"
        ]
    },
    {
        "text": "Data Analysis using Pandas and NumPy",
        "expected": [
            "Data Analysis",
            "Pandas",
            "NumPy"
        ]
    },
    {
        "text": "Communication, teamwork and project management",
        "expected": [
            "Communication",
            "Teamwork",
            "Project Management"
        ]
    },
    {
        "text": "I enjoy reading books and watching movies",
        "expected": []
    },
    {
        "text": "The weather is beautiful and the sky is blue",
        "expected": []
    },
    {
        "text": "I like playing football and listening to music",
        "expected": []
    },
    {
        "text": "The company needs a friendly and punctual employee",
        "expected": []
    },
    {
        "text": "I have experience in Python and communication",
        "expected": ["Python", "Communication"]
    }
]


def evaluate_skill_extraction():

    y_true = []
    y_pred = []

    total_expected = 0
    total_predicted = 0
    correct_cases = 0

    # All canonical skills are included so that
    # true negatives are also counted.
    all_skills = set(
        load_skill_dictionary().values()
    )

    print("\n========== TEST CASE RESULTS ==========")

    for index, case in enumerate(TEST_CASES, start=1):

        expected = set(case["expected"])

        predicted = set(
            extract_skills(case["text"])
        )

        if expected == predicted:
            correct_cases += 1

        total_expected += len(expected)
        total_predicted += len(predicted)

        print(f"\nTest Case {index}")
        print("Expected:", sorted(expected))
        print("Predicted:", sorted(predicted))

        if expected == predicted:
            print("Result: PASS")
        else:
            print("Result: CHECK")

        for skill in all_skills:

            y_true.append(
                1 if skill in expected else 0
            )

            y_pred.append(
                1 if skill in predicted else 0
            )

    precision = precision_score(
        y_true,
        y_pred,
        zero_division=0
    )

    recall = recall_score(
        y_true,
        y_pred,
        zero_division=0
    )

    f1 = f1_score(
        y_true,
        y_pred,
        zero_division=0
    )

    accuracy = accuracy_score(
        y_true,
        y_pred
    )

    print("\n========== MODEL EVALUATION ==========")

    print(f"Precision: {precision * 100:.2f}%")
    print(f"Recall:    {recall * 100:.2f}%")
    print(f"F1-Score:  {f1 * 100:.2f}%")
    print(f"Accuracy:  {accuracy * 100:.2f}%")

    print("\nConfusion Matrix:")
    print(
        confusion_matrix(
            y_true,
            y_pred,
            labels=[0, 1]
        )
    )

    print("\nClassification Report:")
    print(
        classification_report(
            y_true,
            y_pred,
            labels=[0, 1],
            zero_division=0
        )
    )

    print("\nTotal Test Cases:", len(TEST_CASES))
    print("Correct Test Cases:", correct_cases)
    print("Expected Skills:", total_expected)
    print("Predicted Skills:", total_predicted)

    print("\nEvaluation Completed Successfully!")


if __name__ == "__main__":
    evaluate_skill_extraction()
