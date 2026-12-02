
import os
import sys

sys.path.insert(
    0,
    os.path.dirname(os.path.abspath(__file__))
)

from job_ranker import rank_jobs


TEST_CASES = [
    {
        "name": "Python Developer Resume",
        "resume": "Python developer with Flask, SQL and Django experience"
    },
    {
        "name": "Data Analyst Resume",
        "resume": "Data Analysis, Python, Excel, Power BI, Pandas and SQL"
    },
    {
        "name": "AI Engineer Resume",
        "resume": "Artificial Intelligence, Machine Learning, Deep Learning and Python"
    },
    {
        "name": "Web Developer Resume",
        "resume": "HTML, CSS, JavaScript and React developer"
    },
    {
        "name": "Empty Resume",
        "resume": ""
    }
]


def evaluate_job_ranking():

    passed_cases = 0

    print("\n========== JOB RANKING EVALUATION ==========")

    for index, case in enumerate(TEST_CASES, start=1):

        ranked_jobs = rank_jobs(case["resume"])

        # Check whether jobs are returned
        jobs_available = isinstance(ranked_jobs, list)

        # Check ranking order
        scores = [
            job.get("match_score", 0)
            for job in ranked_jobs
        ]

        correctly_sorted = (
            scores == sorted(scores, reverse=True)
        )

        # Check required fields
        structure_correct = all(
            isinstance(job, dict)
            and "match_score" in job
            for job in ranked_jobs
        )

        passed = (
            jobs_available
            and correctly_sorted
            and structure_correct
        )

        if passed:
            passed_cases += 1

        print(f"\nTest Case {index}: {case['name']}")
        print("Jobs Returned:", len(ranked_jobs))
        print("Correctly Sorted:", correctly_sorted)
        print("Valid Structure:", structure_correct)

        for job in ranked_jobs:
            print(
                "Job:",
                job.get("title", "Unknown"),
                "| Match Score:",
                job.get("match_score", 0)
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

    print("\nJob Ranking Evaluation Completed!")


if __name__ == "__main__":
    evaluate_job_ranking()
