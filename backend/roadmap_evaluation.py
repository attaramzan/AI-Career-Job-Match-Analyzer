
import os
import sys

sys.path.insert(
    0,
    os.path.dirname(os.path.abspath(__file__))
)

from career_roadmap import generate_career_roadmap


TEST_CASES = [
    {
        "name": "Beginner Skills",
        "missing_skills": ["Python", "SQL"],
        "expected_stages": ["Beginner"]
    },
    {
        "name": "Intermediate Skills",
        "missing_skills": ["Pandas", "NumPy", "Data Analysis"],
        "expected_stages": ["Intermediate"]
    },
    {
        "name": "Advanced Skills",
        "missing_skills": ["Deep Learning", "TensorFlow", "AWS"],
        "expected_stages": ["Advanced"]
    },
    {
        "name": "Multiple Stage Skills",
        "missing_skills": [
            "Python",
            "Pandas",
            "Machine Learning",
            "Deep Learning",
            "Docker"
        ],
        "expected_stages": [
            "Beginner",
            "Intermediate",
            "Advanced"
        ]
    },
    {
        "name": "Empty Missing Skills",
        "missing_skills": [],
        "expected_stages": []
    },
    {
        "name": "Unknown Skills",
        "missing_skills": [
            "Unknown Skill",
            "Unknown Technology"
        ],
        "expected_stages": []
    }
]


def evaluate_career_roadmap():

    passed_cases = 0

    print("\n========== CAREER ROADMAP EVALUATION ==========")

    for index, case in enumerate(TEST_CASES, start=1):

        roadmap = generate_career_roadmap(
            case["missing_skills"]
        )

        actual_stages = [
            item["stage"]
            for item in roadmap
        ]

        expected_stages = case["expected_stages"]

        stages_correct = (
            actual_stages == expected_stages
        )

        structure_correct = all(
            isinstance(item, dict)
            and all(
                key in item
                for key in [
                    "stage",
                    "duration",
                    "skills",
                    "goal"
                ]
            )
            and isinstance(item["skills"], list)
            and len(item["skills"]) > 0
            for item in roadmap
        )

        passed = stages_correct and structure_correct

        if passed:
            passed_cases += 1

        print(f"\nTest Case {index}: {case['name']}")
        print("Missing Skills:", case["missing_skills"])
        print("Expected Stages:", expected_stages)
        print("Actual Stages:", actual_stages)
        print("Valid Structure:", structure_correct)

        for item in roadmap:
            print(
                f"  {item['stage']} | "
                f"{item['duration']} | "
                f"Skills: {item['skills']}"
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

    print("\nCareer Roadmap Evaluation Completed!")


if __name__ == "__main__":
    evaluate_career_roadmap()
