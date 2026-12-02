
import os
import sys

sys.path.insert(
    0,
    os.path.dirname(os.path.abspath(__file__))
)

from recommendation_engine import generate_recommendations


TEST_CASES = [
    {
        "name": "Single Missing Skill",
        "missing_skills": ["Python"],
        "expected_count": 1
    },
    {
        "name": "Multiple Missing Skills",
        "missing_skills": [
            "Python",
            "SQL",
            "Machine Learning"
        ],
        "expected_count": 3
    },
    {
        "name": "Empty Missing Skills",
        "missing_skills": [],
        "expected_count": 0
    },
    {
        "name": "Unknown Skill",
        "missing_skills": [
            "Unknown Test Skill"
        ],
        "expected_count": 0
    },
    {
        "name": "Mixed Known and Unknown Skills",
        "missing_skills": [
            "Python",
            "Unknown Test Skill"
        ],
        "expected_count": 1
    }
]


def evaluate_recommendation_engine():

    passed_cases = 0

    print("\n========== RECOMMENDATION ENGINE EVALUATION ==========")

    for index, case in enumerate(TEST_CASES, start=1):

        recommendations = generate_recommendations(
            case["missing_skills"]
        )

        actual_count = len(recommendations)
        expected_count = case["expected_count"]

        # Check recommendation count
        count_correct = actual_count == expected_count

        # Check recommendation structure
        structure_correct = all(
            isinstance(item, dict)
            and all(
                key in item
                for key in [
                    "skill",
                    "course",
                    "platform",
                    "action"
                ]
            )
            for item in recommendations
        )

        passed = count_correct and structure_correct

        if passed:
            passed_cases += 1

        print(f"\nTest Case {index}: {case['name']}")
        print("Missing Skills:", case["missing_skills"])
        print("Expected Recommendations:", expected_count)
        print("Actual Recommendations:", actual_count)
        print("Valid Recommendation Structure:", structure_correct)

        if recommendations:
            for recommendation in recommendations:
                print(
                    f"  {recommendation['skill']}: "
                    f"{recommendation['course']} "
                    f"({recommendation['platform']})"
                )

        print("Result:", "PASS" if passed else "CHECK")

    total_cases = len(TEST_CASES)

    success_rate = (
        passed_cases / total_cases
    ) * 100

    print("\n========== EVALUATION SUMMARY ==========")
    print("Total Test Cases:", total_cases)
    print("Passed Test Cases:", passed_cases)
    print("Failed Test Cases:", total_cases - passed_cases)
    print(f"Test Success Rate: {success_rate:.2f}%")

    print("\nRecommendation Engine Evaluation Completed!")


if __name__ == "__main__":
    evaluate_recommendation_engine()
