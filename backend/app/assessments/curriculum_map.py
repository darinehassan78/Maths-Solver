"""The verified Curriculum -> Year/Grade -> Course -> Topic -> Subtopic map
(Rule 6 of the spec). This is the single gate a question must pass through
before it can ever reach a student.

START-SMALL SCOPE: only Edexcel IGCSE Mathematics A, Higher tier, Year 10
is populated for now (see the project's `DARINE/IGCSE` resource folder —
by far the deepest set of source material, and the curriculum this app's
Newton-Notes coverage is most built-out for). Every other
curriculum/year/course/topic combination is intentionally ABSENT rather
than guessed. `is_verified(...)` returns False for anything not listed
here, and callers must treat that as CURRICULUM_MAPPING_UNVERIFIED, not as
"assume it's fine" (Rule 7).

Uses the same curriculum label as app.core.curriculum_data.Curriculum.GCSE_IGCSE
("GCSE / IGCSE") so this map's curriculum key lines up with the rest of the
app, without importing or modifying that module's behaviour.
"""
from app.core.curriculum_data import Curriculum

CURRICULUM_MAPPING_UNVERIFIED = "CURRICULUM_MAPPING_UNVERIFIED"

# One subtopic node: skills examined + the prerequisite skills a diagnostic
# assessment should probe if a student is weak here (Rule 9).
_SubtopicNode = dict


VERIFIED_CURRICULUM_MAP: dict = {
    Curriculum.GCSE_IGCSE.value: {
        "exam_board": "Edexcel",
        "qualification": "IGCSE Mathematics A",
        "years": {
            "Year 10": {
                "courses": {
                    "Higher": {
                        "topics": {
                            "Algebra": {
                                "subtopics": {
                                    "Quadratic Equations": {
                                        "skills": [
                                            "Factorising a quadratic (a=1 and a>1)",
                                            "Solving with the quadratic formula",
                                            "Using the discriminant to determine the number of roots",
                                            "Forming and solving a quadratic from a worded context",
                                        ],
                                        "prerequisites": [
                                            "Expanding double brackets",
                                            "Solving linear equations",
                                            "Negative number arithmetic",
                                            "Rearranging formulae",
                                        ],
                                    },
                                    "Simultaneous Equations": {
                                        "skills": [
                                            "Solving linear simultaneous equations by elimination",
                                            "Solving linear simultaneous equations by substitution",
                                            "Solving linear-quadratic simultaneous equations",
                                            "Forming simultaneous equations from a worded context",
                                        ],
                                        "prerequisites": [
                                            "Solving linear equations",
                                            "Expanding double brackets",
                                            "Rearranging formulae",
                                            "Negative number arithmetic",
                                        ],
                                    },
                                    "Inequalities": {
                                        "skills": [
                                            "Solving a linear inequality",
                                            "Solving a quadratic inequality",
                                        ],
                                        "prerequisites": [
                                            "Solving linear equations",
                                            "Negative number arithmetic",
                                            "Expanding double brackets",
                                            "Solving a quadratic by factorising",
                                        ],
                                    },
                                    "Sequences": {
                                        "skills": [
                                            "Finding terms of an arithmetic sequence",
                                            "Finding the nth term of an arithmetic sequence",
                                            "Determining whether a value is a term of a sequence",
                                            "Finding the nth term of a quadratic sequence",
                                            "Finding terms of a geometric sequence",
                                        ],
                                        "prerequisites": [
                                            "Solving linear equations",
                                            "Negative number arithmetic",
                                            "Solving simultaneous equations",
                                            "Solving a quadratic by factorising",
                                        ],
                                    },
                                    "Straight-Line Graphs": {
                                        "skills": [
                                            "Finding the gradient and intercept from y=mx+c",
                                            "Finding the gradient between two points",
                                            "Finding the midpoint of a line segment",
                                            "Finding the length of a line segment",
                                            "Finding the equation of a line given a gradient and a point",
                                            "Finding the equation of a line through two points",
                                            "Working with parallel and perpendicular lines",
                                        ],
                                        "prerequisites": [
                                            "Solving linear equations",
                                            "Negative number arithmetic",
                                            "Rearranging formulae",
                                            "Finding the hypotenuse with Pythagoras' theorem",
                                        ],
                                    },
                                },
                            },
                            "Trigonometry": {
                                "subtopics": {
                                    "Sine and Cosine Rule": {
                                        "skills": [
                                            "Choosing between sine rule and cosine rule",
                                            "Finding a missing side with the cosine rule",
                                            "Finding a missing angle with the cosine rule",
                                            "Finding a missing side/angle with the sine rule",
                                            "Finding the area of a triangle with 1/2 ab sin C",
                                            "The ambiguous case of the sine rule",
                                        ],
                                        "prerequisites": [
                                            "Right-angled trigonometry (SOHCAHTOA)",
                                            "Rearranging formulae",
                                            "Rounding to significant figures / decimal places",
                                            "Labelling triangle sides and angles correctly",
                                        ],
                                    },
                                },
                            },
                            "Number": {
                                "subtopics": {
                                    "Indices and Surds": {
                                        "skills": [
                                            "Applying the laws of indices (multiplication, division, power of a power)",
                                            "Evaluating zero, negative and fractional indices",
                                            "Simplifying a surd",
                                            "Rationalising a monomial denominator",
                                            "Rationalising a binomial denominator",
                                        ],
                                        "prerequisites": [
                                            "Prime factorisation",
                                            "Multiplying and dividing fractions",
                                            "Expanding double brackets",
                                        ],
                                    },
                                    "Percentages, Ratio and Proportion": {
                                        "skills": [
                                            "Percentage increase and decrease",
                                            "Reverse percentage problems",
                                            "Compound interest",
                                            "Sharing an amount in a given ratio",
                                            "Simplifying a ratio",
                                            "Direct proportion",
                                            "Inverse proportion",
                                        ],
                                        "prerequisites": [
                                            "Fraction and decimal arithmetic",
                                            "Multiplying and dividing",
                                            "Solving linear equations",
                                        ],
                                    },
                                },
                            },
                            "Geometry": {
                                "subtopics": {
                                    "Circle Theorems": {
                                        "skills": [
                                            "Angle in a semicircle is 90 degrees",
                                            "Angle at the centre is twice the angle at the circumference",
                                            "Angles in the same segment are equal",
                                            "Opposite angles in a cyclic quadrilateral sum to 180 degrees",
                                            "Tangent is perpendicular to the radius",
                                            "Two tangents from an external point are equal in length",
                                            "Alternate segment theorem",
                                        ],
                                        "prerequisites": [
                                            "Angle facts (angles on a line, angles in a triangle)",
                                            "Pythagoras' theorem",
                                            "Solving linear equations",
                                            "Isosceles triangle properties",
                                        ],
                                    },
                                    "Pythagoras' Theorem and Right-Angled Trigonometry": {
                                        "skills": [
                                            "Finding the hypotenuse with Pythagoras' theorem",
                                            "Finding a shorter side with Pythagoras' theorem",
                                            "Using SOHCAHTOA to find a missing side",
                                            "Using SOHCAHTOA to find a missing angle",
                                            "Angles of elevation and depression",
                                        ],
                                        "prerequisites": [
                                            "Squares and square roots",
                                            "Rearranging formulae",
                                            "Rounding to significant figures / decimal places",
                                        ],
                                    },
                                    "Area, Volume and Surface Area": {
                                        "skills": [
                                            "Area of compound shapes",
                                            "Area and circumference of a circle",
                                            "Volume of a prism",
                                            "Volume of a cylinder",
                                            "Surface area of a cuboid",
                                            "Volume of a cone or pyramid",
                                            "Volume of a sphere or hemisphere",
                                        ],
                                        "prerequisites": [
                                            "Substituting into a formula",
                                            "Rounding to significant figures / decimal places",
                                            "Rearranging formulae",
                                        ],
                                    },
                                    "Similarity and Congruence": {
                                        "skills": [
                                            "Finding a linear scale factor",
                                            "Finding a missing length using a scale factor",
                                            "Area scale factor for similar shapes",
                                            "Volume scale factor for similar solids",
                                            "Congruence criteria (SSS, SAS, ASA, RHS)",
                                        ],
                                        "prerequisites": [
                                            "Solving linear equations",
                                            "Area, Volume and Surface Area basics",
                                        ],
                                    },
                                },
                            },
                            "Probability": {
                                "subtopics": {
                                    "Tree Diagrams and Venn Diagrams": {
                                        "skills": [
                                            "Finding probability from a two-way table or bag of objects",
                                            "Using a tree diagram for independent events (with replacement)",
                                            "Using a tree diagram for dependent events (without replacement)",
                                            "Reading and constructing a Venn diagram",
                                            "Using set notation and inclusion-exclusion for two sets",
                                            "Testing two events for independence",
                                        ],
                                        "prerequisites": [
                                            "Multiplying and adding fractions",
                                            "Solving linear equations",
                                            "Basic probability rules (probabilities sum to 1)",
                                        ],
                                    },
                                },
                            },
                            "Statistics": {
                                "subtopics": {
                                    "Averages and Range": {
                                        "skills": [
                                            "Calculating the mean, median, mode and range from a list",
                                            "Calculating the mean from a frequency table",
                                            "Estimating the mean from a grouped frequency table",
                                            "Finding a missing value given the mean",
                                            "Combining the mean of two groups",
                                        ],
                                        "prerequisites": [
                                            "Ordering numbers",
                                            "Fraction and decimal arithmetic",
                                            "Solving linear equations",
                                        ],
                                    },
                                    "Cumulative Frequency and Box Plots": {
                                        "skills": [
                                            "Reading cumulative frequency from a table",
                                            "Estimating the median from cumulative frequency",
                                            "Finding the interquartile range",
                                            "Reading and interpreting a box plot",
                                            "Identifying outliers using the IQR",
                                        ],
                                        "prerequisites": [
                                            "Calculating the mean, median, mode and range from a list",
                                            "Fraction and decimal arithmetic",
                                            "Solving linear equations",
                                        ],
                                    },
                                },
                            },
                        },
                    },
                },
            },
        },
    },
}


def get_verified_node(curriculum: str, year_grade: str, course: str, topic: str, subtopic: str) -> _SubtopicNode | None:
    """Returns the subtopic's verified node, or None if this exact chain
    isn't in the verified map yet. Callers MUST treat None as
    CURRICULUM_MAPPING_UNVERIFIED and refuse to show/generate the question
    rather than guessing (Rule 7/8).
    """
    try:
        return (
            VERIFIED_CURRICULUM_MAP[curriculum]["years"][year_grade]["courses"][course]["topics"][topic]["subtopics"][
                subtopic
            ]
        )
    except KeyError:
        return None


def is_verified(curriculum: str, year_grade: str, course: str, topic: str, subtopic: str) -> bool:
    return get_verified_node(curriculum, year_grade, course, topic, subtopic) is not None


def verified_exam_board_and_qualification(curriculum: str) -> tuple[str, str] | None:
    entry = VERIFIED_CURRICULUM_MAP.get(curriculum)
    if entry is None:
        return None
    return entry["exam_board"], entry["qualification"]


def list_verified_tree() -> dict:
    """A trimmed tree (curriculum -> year -> course -> topic -> [subtopics])
    for the frontend selector, so it only ever offers choices that are
    actually verified rather than the full theoretical space.
    """
    tree: dict = {}
    for curriculum, cdata in VERIFIED_CURRICULUM_MAP.items():
        tree[curriculum] = {
            "exam_board": cdata["exam_board"],
            "qualification": cdata["qualification"],
            "years": {
                year: {
                    "courses": {
                        course: {
                            "topics": {
                                topic: sorted(tdata["subtopics"].keys())
                                for topic, tdata in course_data["topics"].items()
                            }
                        }
                        for course, course_data in ydata["courses"].items()
                    }
                }
                for year, ydata in cdata["years"].items()
            },
        }
    return tree
