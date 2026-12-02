
import os
import sys

sys.path.insert(
    0,
    os.path.dirname(os.path.abspath(__file__))
)

from skill_extractor import compare_skills
from match_calculator import generate_match_result


TEST_CASES = [
    {
        "name": "Perfect Skill Match",
        "resume": "Python developer with SQL and Flask experience",
        "job": "We need a Python developer with SQL and Flask experience",
        "expected_skill_score": 100.0
    },
    {
        "name": "Partial Skill Match",
        "resume": "Python developer with SQL experience",
        "job": "Python developer with SQL, Flask and Django experience",
        "expected_skill_score": 50.0
    },
    {
        "name": "No Skill Match",
        "resume": "Python developer with Flask experience",
        "job": "Java developer with HTML and CSS experience",
        "expected_skill_score": 0.0
    },
    {
        "name": "Empty Resume",
        "resume": "",
        "job": "Python developer with SQL experience",
        "expected_skill_score": 0.0
    },
    {
        "name": "Empty Job Description",
        "resume": "Python developer with SQL experience",
        "job": "",
        "expected_skill_score": 0.0
    }
]


def evaluate_match_calculator():

    passed_cases = 0

    print("\n========== JOB MATCH EVALUATION ==========")

    for index, case in enumerate(TEST_CASES, start=1):

        skill_data = compare_skills(
            case["resume"],
            case["job"]
        )

        result = generate_match_result(
            skill_data,
            case["resume"],
            case["job"]
        )

        actual_score = result["skill_match_score"]
        expected_score = case["expected_skill_score"]

        passed = abs(
            actual_score - expected_score
        ) < 0.01

        if passed:
            passed_cases += 1

        print(f"\nTest Case {index}: {case['name']}")
        print("Expected Skill Score:", expected_score)
        print("Actual Skill Score:", actual_score)
        print("Text Similarity Score:", result["text_similarity_score"])
        print("Final Match Score:", result["match_score"])
        print("Matching Skills:", result["matching_skills"])
        print("Missing Skills:", result["missing_skills"])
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

    print("\nJob Match Evaluation Completed!")


if __name__ == "__main__":
    evaluate_match_calculator()
