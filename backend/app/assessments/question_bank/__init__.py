"""Question-bank registry. Collects every hand-authored, verified
Question list into one flat bank, keyed by id, so the generators never
need to know which file a question came from.
"""
from app.assessments.question_bank.gcse_edexcel_y10_algebra_inequalities import (
    ALGEBRA_INEQUALITIES,
)
from app.assessments.question_bank.gcse_edexcel_y10_algebra_quadratic_equations import (
    ALGEBRA_QUADRATIC_EQUATIONS,
)
from app.assessments.question_bank.gcse_edexcel_y10_algebra_sequences import (
    ALGEBRA_SEQUENCES,
)
from app.assessments.question_bank.gcse_edexcel_y10_algebra_simultaneous_equations import (
    ALGEBRA_SIMULTANEOUS_EQUATIONS,
)
from app.assessments.question_bank.gcse_edexcel_y10_algebra_straight_line_graphs import (
    ALGEBRA_STRAIGHT_LINE_GRAPHS,
)
from app.assessments.question_bank.gcse_edexcel_y10_geometry_area_volume_and_surface_area import (
    GEOMETRY_AREA_VOLUME_AND_SURFACE_AREA,
)
from app.assessments.question_bank.gcse_edexcel_y10_geometry_circle_theorems import (
    GEOMETRY_CIRCLE_THEOREMS,
)
from app.assessments.question_bank.gcse_edexcel_y10_geometry_pythagoras_and_trigonometry import (
    GEOMETRY_PYTHAGORAS_AND_TRIGONOMETRY,
)
from app.assessments.question_bank.gcse_edexcel_y10_geometry_similarity_and_congruence import (
    GEOMETRY_SIMILARITY_AND_CONGRUENCE,
)
from app.assessments.question_bank.gcse_edexcel_y10_number_indices_and_surds import (
    NUMBER_INDICES_AND_SURDS,
)
from app.assessments.question_bank.gcse_edexcel_y10_number_percentages_ratio_and_proportion import (
    NUMBER_PERCENTAGES_RATIO_AND_PROPORTION,
)
from app.assessments.question_bank.gcse_edexcel_y10_probability_tree_and_venn_diagrams import (
    PROBABILITY_TREE_AND_VENN_DIAGRAMS,
)
from app.assessments.question_bank.gcse_edexcel_y10_statistics_averages_and_range import (
    STATISTICS_AVERAGES_AND_RANGE,
)
from app.assessments.question_bank.gcse_edexcel_y10_statistics_cumulative_frequency_and_box_plots import (
    STATISTICS_CUMULATIVE_FREQUENCY_AND_BOX_PLOTS,
)
from app.assessments.question_bank.gcse_edexcel_y10_trigonometry_sine_cosine_rule import (
    TRIGONOMETRY_SINE_COSINE_RULE,
)
from app.assessments.schemas import Question

ALL_QUESTIONS: list[Question] = [
    *ALGEBRA_QUADRATIC_EQUATIONS,
    *ALGEBRA_SIMULTANEOUS_EQUATIONS,
    *ALGEBRA_INEQUALITIES,
    *ALGEBRA_SEQUENCES,
    *ALGEBRA_STRAIGHT_LINE_GRAPHS,
    *TRIGONOMETRY_SINE_COSINE_RULE,
    *NUMBER_INDICES_AND_SURDS,
    *NUMBER_PERCENTAGES_RATIO_AND_PROPORTION,
    *GEOMETRY_CIRCLE_THEOREMS,
    *GEOMETRY_PYTHAGORAS_AND_TRIGONOMETRY,
    *GEOMETRY_AREA_VOLUME_AND_SURFACE_AREA,
    *GEOMETRY_SIMILARITY_AND_CONGRUENCE,
    *PROBABILITY_TREE_AND_VENN_DIAGRAMS,
    *STATISTICS_AVERAGES_AND_RANGE,
    *STATISTICS_CUMULATIVE_FREQUENCY_AND_BOX_PLOTS,
]

QUESTIONS_BY_ID: dict[str, Question] = {q.id: q for q in ALL_QUESTIONS}
