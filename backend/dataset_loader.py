
import os
import pandas as pd
from functools import lru_cache


# Project dataset folder
BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

DATASET_DIR = os.path.join(
    BASE_DIR, "dataset"
)


@lru_cache(maxsize=1)
def load_esco_skills():

    file_path = os.path.join(
        DATASET_DIR, "skills_en.csv"
    )

    return pd.read_csv(
        file_path,
        encoding="utf-8-sig"
    )


@lru_cache(maxsize=1)
def load_esco_occupations():

    file_path = os.path.join(
        DATASET_DIR, "occupations_en.csv"
    )

    return pd.read_csv(
        file_path,
        encoding="utf-8-sig"
    )


@lru_cache(maxsize=1)
def load_occupation_skill_relations():

    file_path = os.path.join(
        DATASET_DIR,
        "occupationSkillRelations_en.csv"
    )

    return pd.read_csv(
        file_path,
        encoding="utf-8-sig"
    )


def get_esco_skill_names():

    skills_df = load_esco_skills()

    return (
        skills_df["preferredLabel"]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )


def get_esco_skill_aliases():

    skills_df = load_esco_skills()

    aliases = {}

    for _, row in skills_df.iterrows():

        preferred = str(
            row["preferredLabel"]
        ).strip()

        if not preferred or preferred.lower() == "nan":
            continue

        aliases[preferred.lower()] = preferred

        alternative_labels = row.get(
            "altLabels", ""
        )

        if pd.notna(alternative_labels):

            for alias in str(
                alternative_labels
            ).split("\n"):

                alias = alias.strip()

                if alias:
                    aliases[alias.lower()] = preferred

    return aliases


def get_occupation_skills(occupation_name):

    relations_df = load_occupation_skill_relations()

    matched = relations_df[
        relations_df["occupationLabel"].str.lower()
        == occupation_name.lower()
    ]

    return (
        matched["skillLabel"]
        .dropna()
        .unique()
        .tolist()
    )
