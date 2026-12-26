from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.auth.dependencies import get_current_user_for_ai
from app.billing.access import require_content_access
from app.content.algebraic_fractions import ALGEBRAIC_FRACTIONS
from app.content.algebraic_proof import ALGEBRAIC_PROOF
from app.content.arithmetic_sequences import ARITHMETIC_SEQUENCES
from app.content.basic_probability_rules import BASIC_PROBABILITY_RULES
from app.content.binomial_distribution import BINOMIAL_DISTRIBUTION
from app.content.binomial_expansion import BINOMIAL_EXPANSION
from app.content.binomial_theorem import BINOMIAL_THEOREM
from app.content.box_plots_cumulative_frequency import BOX_PLOTS_CUMULATIVE_FREQUENCY
from app.content.circle_theorems import CIRCLE_THEOREMS
from app.content.column_vectors_and_translations import COLUMN_VECTORS_AND_TRANSLATIONS
from app.content.completing_the_square import COMPLETING_THE_SQUARE
from app.content.composite_and_inverse_functions import COMPOSITE_AND_INVERSE_FUNCTIONS
from app.content.compound_and_simple_interest import COMPOUND_AND_SIMPLE_INTEREST
from app.content.conditional_probability import CONDITIONAL_PROBABILITY
from app.content.differentiation_power_rule import DIFFERENTIATION_POWER_RULE
from app.content.direct_and_inverse_proportion import DIRECT_AND_INVERSE_PROPORTION
from app.content.equation_of_a_straight_line import EQUATION_OF_A_STRAIGHT_LINE
from app.content.expanding_and_factorising import EXPANDING_AND_FACTORISING
from app.content.factorising_methods import FACTORISING_METHODS
from app.content.financial_maths import FINANCIAL_MATHS
from app.content.geometric_sequences import GEOMETRIC_SEQUENCES
from app.content.graph_transformations import GRAPH_TRANSFORMATIONS
from app.content.histograms import HISTOGRAMS
from app.content.hypothesis_testing_mean import HYPOTHESIS_TESTING_MEAN
from app.content.indices_and_surds import INDICES_AND_SURDS
from app.content.inequalities import INEQUALITIES
from app.content.integration_power_rule import INTEGRATION_POWER_RULE
from app.content.introduction_to_complex_numbers import INTRODUCTION_TO_COMPLEX_NUMBERS
from app.content.iterative_methods import ITERATIVE_METHODS
from app.content.laws_of_logarithms import LAWS_OF_LOGARITHMS
from app.content.least_squares_regression import LEAST_SQUARES_REGRESSION
from app.content.matrix_basics import MATRIX_BASICS
from app.content.mean_median_mode_spread import MEAN_MEDIAN_MODE_SPREAD
from app.content.modulus_function import MODULUS_FUNCTION
from app.content.normal_distribution import NORMAL_DISTRIBUTION
from app.content.number_sets_and_set_notation import NUMBER_SETS_AND_SET_NOTATION
from app.content.polynomial_division import POLYNOMIAL_DIVISION
from app.content.polynomial_functions import POLYNOMIAL_FUNCTIONS
from app.content.sketching_polynomials import SKETCHING_POLYNOMIALS
from app.content.synthetic_division import SYNTHETIC_DIVISION
from app.content.vectors_3d_and_products import VECTORS_3D_AND_PRODUCTS
from app.content.vector_equations_of_lines import VECTOR_EQUATIONS_OF_LINES
from app.content.vector_kinematics import VECTOR_KINEMATICS
from app.content.graph_theory_and_adjacency_matrices import GRAPH_THEORY_AND_ADJACENCY_MATRICES
from app.content.graph_algorithms import GRAPH_ALGORITHMS
from app.content.prime_factorisation_hcf_lcm import PRIME_FACTORISATION_HCF_LCM
from app.content.proof_by_induction import PROOF_BY_INDUCTION
from app.content.quadratic_formula_and_discriminant import QUADRATIC_FORMULA_AND_DISCRIMINANT
from app.content.ratio_and_proportion import RATIO_AND_PROPORTION
from app.content.rearranging_formulae import REARRANGING_FORMULAE
from app.content.right_angled_trigonometry import RIGHT_ANGLED_TRIGONOMETRY
from app.content.roots_of_polynomials import ROOTS_OF_POLYNOMIALS
from app.content.scatter_graphs_and_correlation import SCATTER_GRAPHS_AND_CORRELATION
from app.content.sequences_and_series_exam_guide import SEQUENCES_AND_SERIES_EXAM_GUIDE
from app.content.separable_differential_equations import SEPARABLE_DIFFERENTIAL_EQUATIONS
from app.content.simultaneous_equations import SIMULTANEOUS_EQUATIONS
from app.content.sine_cosine_rule import SINE_COSINE_RULE
from app.content.sinusoidal_functions import SINUSOIDAL_FUNCTIONS
from app.content.sketching_quadratic_graphs import SKETCHING_QUADRATIC_GRAPHS
from app.content.sketching_standard_graphs import SKETCHING_STANDARD_GRAPHS
from app.content.standard_deviation_and_variance import STANDARD_DEVIATION_AND_VARIANCE
from app.content.standard_form import STANDARD_FORM
from app.content.stem_and_leaf_diagrams import STEM_AND_LEAF_DIAGRAMS
from app.content.surface_area_and_volume import SURFACE_AREA_AND_VOLUME
from app.content.suvat_kinematics import SUVAT_KINEMATICS
from app.content.pictures import with_picture
from app.content.syllabus import PAGE_SECTION, SECTION_COLOUR, SYLLABI, general_syllabus
from app.content.textbook_courses import COURSES, get_course, iter_pages, load_page
from app.content.three_dimensional_trigonometry import THREE_DIMENSIONAL_TRIGONOMETRY
from app.content.tree_and_venn_diagrams import TREE_AND_VENN_DIAGRAMS
from app.content.upper_and_lower_bounds import UPPER_AND_LOWER_BOUNDS
from app.content.percentage_error import PERCENTAGE_ERROR
from app.content.definite_integrals import DEFINITE_INTEGRALS
from app.content.area_between_curves import AREA_BETWEEN_CURVES
from app.content.trapezoidal_rule import TRAPEZOIDAL_RULE
from app.content.vector_basics import VECTOR_BASICS
from app.core.curriculum_data import Curriculum
from app.db.session import get_db
from app.schemas.notes import MethodsGuideContent, NoteContent, NotesRequest
from app.services.notes_service import generate_verified_notes

router = APIRouter(prefix="/api/notes", tags=["notes"])

# Slug -> static, hand-verified content (see app/content/*.py docstrings for
# why static rather than always-live). Add more slugs here only once each
# topic has been generated, verified, and approved the same way.
_AVAILABLE_TOPICS: dict[str, NoteContent] = {
    "completing-the-square": COMPLETING_THE_SQUARE,
    "composite-and-inverse-functions": COMPOSITE_AND_INVERSE_FUNCTIONS,
    "quadratic-formula-and-discriminant": QUADRATIC_FORMULA_AND_DISCRIMINANT,
    "sketching-quadratic-graphs": SKETCHING_QUADRATIC_GRAPHS,
    "expanding-and-factorising": EXPANDING_AND_FACTORISING,
    "indices-and-surds": INDICES_AND_SURDS,
    "simultaneous-equations": SIMULTANEOUS_EQUATIONS,
    "inequalities": INEQUALITIES,
    "algebraic-fractions": ALGEBRAIC_FRACTIONS,
    "polynomial-division": POLYNOMIAL_DIVISION,
    "synthetic-division": SYNTHETIC_DIVISION,
    "polynomial-functions": POLYNOMIAL_FUNCTIONS,
    "sketching-polynomials": SKETCHING_POLYNOMIALS,
    "modulus-function": MODULUS_FUNCTION,
    "binomial-expansion": BINOMIAL_EXPANSION,
    "binomial-theorem": BINOMIAL_THEOREM,
    "arithmetic-sequences": ARITHMETIC_SEQUENCES,
    "geometric-sequences": GEOMETRIC_SEQUENCES,
    "standard-form": STANDARD_FORM,
    "rearranging-formulae": REARRANGING_FORMULAE,
    "direct-and-inverse-proportion": DIRECT_AND_INVERSE_PROPORTION,
    "algebraic-proof": ALGEBRAIC_PROOF,
    "prime-factorisation-hcf-lcm": PRIME_FACTORISATION_HCF_LCM,
    "iterative-methods": ITERATIVE_METHODS,
    "right-angled-trigonometry": RIGHT_ANGLED_TRIGONOMETRY,
    "equation-of-a-straight-line": EQUATION_OF_A_STRAIGHT_LINE,
    "laws-of-logarithms": LAWS_OF_LOGARITHMS,
    "vector-basics": VECTOR_BASICS,
    "vectors-3d-and-products": VECTORS_3D_AND_PRODUCTS,
    "vector-equations-of-lines": VECTOR_EQUATIONS_OF_LINES,
    "vector-kinematics": VECTOR_KINEMATICS,
    "graph-theory-and-adjacency-matrices": GRAPH_THEORY_AND_ADJACENCY_MATRICES,
    "graph-algorithms": GRAPH_ALGORITHMS,
    "differentiation-power-rule": DIFFERENTIATION_POWER_RULE,
    "basic-probability-rules": BASIC_PROBABILITY_RULES,
    "integration-power-rule": INTEGRATION_POWER_RULE,
    "definite-integrals": DEFINITE_INTEGRALS,
    "area-between-curves": AREA_BETWEEN_CURVES,
    "trapezoidal-rule": TRAPEZOIDAL_RULE,
    "introduction-to-complex-numbers": INTRODUCTION_TO_COMPLEX_NUMBERS,
    "mean-median-mode-spread": MEAN_MEDIAN_MODE_SPREAD,
    "matrix-basics": MATRIX_BASICS,
    "suvat-kinematics": SUVAT_KINEMATICS,
    "binomial-distribution": BINOMIAL_DISTRIBUTION,
    "separable-differential-equations": SEPARABLE_DIFFERENTIAL_EQUATIONS,
    "normal-distribution": NORMAL_DISTRIBUTION,
    "proof-by-induction": PROOF_BY_INDUCTION,
    "hypothesis-testing-mean": HYPOTHESIS_TESTING_MEAN,
    "least-squares-regression": LEAST_SQUARES_REGRESSION,
    "roots-of-polynomials": ROOTS_OF_POLYNOMIALS,
    "sine-cosine-rule": SINE_COSINE_RULE,
    "circle-theorems": CIRCLE_THEOREMS,
    "surface-area-and-volume": SURFACE_AREA_AND_VOLUME,
    "tree-and-venn-diagrams": TREE_AND_VENN_DIAGRAMS,
    "histograms": HISTOGRAMS,
    "box-plots-cumulative-frequency": BOX_PLOTS_CUMULATIVE_FREQUENCY,
    "compound-and-simple-interest": COMPOUND_AND_SIMPLE_INTEREST,
    "ratio-and-proportion": RATIO_AND_PROPORTION,
    "graph-transformations": GRAPH_TRANSFORMATIONS,
    "sinusoidal-functions": SINUSOIDAL_FUNCTIONS,
    "number-sets-and-set-notation": NUMBER_SETS_AND_SET_NOTATION,
    "upper-and-lower-bounds": UPPER_AND_LOWER_BOUNDS,
    "percentage-error": PERCENTAGE_ERROR,
    "three-dimensional-trigonometry": THREE_DIMENSIONAL_TRIGONOMETRY,
    "column-vectors-and-translations": COLUMN_VECTORS_AND_TRANSLATIONS,
    "stem-and-leaf-diagrams": STEM_AND_LEAF_DIAGRAMS,
    "scatter-graphs-and-correlation": SCATTER_GRAPHS_AND_CORRELATION,
    "standard-deviation-and-variance": STANDARD_DEVIATION_AND_VARIANCE,
    "conditional-probability": CONDITIONAL_PROBABILITY,
    "sketching-standard-graphs": SKETCHING_STANDARD_GRAPHS,
    "financial-maths": FINANCIAL_MATHS,
}
# Pages with their "Picture it" diagrams built (app/content/pictures.py).
# Built on first request rather than at import: all of them together take a
# few seconds of SymPy work, which would slow every cold start.
_PICTURED: dict[str, NoteContent] = {}


def library_page(slug: str) -> NoteContent | None:
    content = _AVAILABLE_TOPICS.get(slug)
    if content is None:
        return None
    if slug not in _PICTURED:
        _PICTURED[slug] = with_picture(slug, content)
    return _PICTURED[slug]

# Separate namespace for "toolkit" pages (MethodsGuideContent) — a
# structurally different shape (several mini worked examples, not one),
# so it isn't mixed into _AVAILABLE_TOPICS/NoteContent above, but it's
# still surfaced through the same /available listing so the notes landing
# page can show it as a normal card.
_AVAILABLE_GUIDES: dict[str, MethodsGuideContent] = {
    "factorising-methods": FACTORISING_METHODS,
    "sequences-and-series-exam-guide": SEQUENCES_AND_SERIES_EXAM_GUIDE,
}


@router.get("/available")
def list_available_topics():
    """Lets the frontend know which topics/guides have a real notes page
    yet, so it can show an honest empty state for everything else instead
    of a broken link. Returns enough metadata (broad topic, title,
    curriculum, applicable_curricula, difficulty, kind) for the landing
    page's curriculum -> topic -> subtopic tree to group/filter/display
    cards without an extra fetch per slug.
    """
    entries = [
        {
            "slug": slug,
            "topic": content.topic,
            "topic_title": content.topic_title,
            "curriculum": content.curriculum,
            "applicable_curricula": content.applicable_curricula,
            "level": content.level,
            "difficulty": content.difficulty,
            "kind": "topic",
        }
        for slug, content in _AVAILABLE_TOPICS.items()
    ] + [
        {
            "slug": slug,
            "topic": content.topic,
            "topic_title": content.topic_title,
            "curriculum": content.curriculum,
            "applicable_curricula": content.applicable_curricula,
            "level": content.level,
            "difficulty": content.difficulty,
            "kind": "guide",
        }
        for slug, content in _AVAILABLE_GUIDES.items()
    ]
    return {
        "slugs": [*_AVAILABLE_TOPICS.keys(), *_AVAILABLE_GUIDES.keys()],
        "topics": entries,
    }


@router.get("/sample/{slug}", response_model=NoteContent, dependencies=[Depends(require_content_access)])
def get_sample_notes(slug: str):
    content = library_page(slug)
    if content is None:
        raise HTTPException(404, f"No notes available yet for {slug!r}.")
    return content


@router.get("/methods-guide/{slug}", response_model=MethodsGuideContent, dependencies=[Depends(require_content_access)])
def get_methods_guide(slug: str):
    content = _AVAILABLE_GUIDES.get(slug)
    if content is None:
        raise HTTPException(404, f"No methods guide available yet for {slug!r}.")
    return content


@router.get("/syllabus")
def get_syllabus():
    """The finished library in syllabus order, per curriculum: numbered,
    colour-coded sections -> groups -> pages (see app/content/syllabus.py).
    Planned topics with no page yet come back with `available: False`."""
    library = {**_AVAILABLE_TOPICS, **_AVAILABLE_GUIDES}

    def resolve(item) -> dict:
        if isinstance(item, dict) and "course" in item:
            # A textbook-course page: listed as "coming soon" until written.
            note = load_page(item["course"], item["slug"])
            title = note.topic_title if note else next(
                p["subtopic"] for _, _, p in iter_pages(get_course(item["course"])) if p["slug"] == item["slug"]
            )
            return {
                "slug": item["slug"] if note else None,
                "title": title,
                "kind": "course",
                "difficulty": note.difficulty if note else None,
                "available": note is not None,
                "href": f"/notes/course?c={item['course']}&s={item['slug']}" if note else None,
            }
        if isinstance(item, dict):
            return {"slug": None, "title": item["planned"], "kind": "planned", "difficulty": None, "available": False, "href": None}
        content = library[item]
        return {
            "slug": item,
            "title": content.topic_title,
            "kind": "guide" if item in _AVAILABLE_GUIDES else "topic",
            "difficulty": content.difficulty,
            "available": True,
            "href": f"/notes/{item}",
        }

    def resolve_sections(sections: list[dict]) -> list[dict]:
        return [
            {
                "number": s["number"],
                "title": s["title"],
                "colour": s["colour"],
                "groups": [{"title": g["title"], "items": [resolve(i) for i in g["items"]]} for g in s["groups"]],
            }
            for s in sections
        ]

    curricula = {name: resolve_sections(sections) for name, sections in SYLLABI.items()}
    curricula[Curriculum.OTHER.value] = resolve_sections(general_syllabus(list(library)))
    return {
        "curricula": curricula,
        # Fallback section for a notes page opened without a curriculum.
        "page_sections": {
            slug: {"title": title, "colour": SECTION_COLOUR[title]} for slug, title in PAGE_SECTION.items()
        },
    }


@router.get("/courses")
def list_courses():
    """Textbook courses (book -> chapter -> page), kept apart from the
    finished library above. A page is `available` once Newton's generated
    JSON for it exists; the frontend lists the rest as "coming soon".
    """
    courses = []
    for course in COURSES:
        books = []
        for book in course["books"]:
            chapters = []
            for chapter in book["chapters"]:
                pages = []
                for page in chapter["pages"]:
                    note = load_page(course["id"], page["slug"])
                    pages.append(
                        {
                            "slug": page["slug"],
                            "sections": page["sections"],
                            "topic": page["topic"],
                            "title": note.topic_title if note else page["subtopic"],
                            "difficulty": note.difficulty if note else None,
                            "available": note is not None,
                        }
                    )
                chapters.append({"number": chapter["number"], "title": chapter["title"], "pages": pages})
            books.append(
                    {"id": book["id"], "title": book["title"], "level": book["level"], "colour": book["colour"], "chapters": chapters}
                )
        courses.append(
            {
                "id": course["id"],
                "title": course["title"],
                "curriculum": course["curriculum"],
                "applicable_curricula": course["applicable_curricula"],
                "books": books,
            }
        )
    return {"courses": courses}


@router.get("/courses/{course_id}/{slug}", response_model=NoteContent, dependencies=[Depends(require_content_access)])
def get_course_page(course_id: str, slug: str):
    course = get_course(course_id)
    if course is None or slug not in {page["slug"] for _, _, page in iter_pages(course)}:
        raise HTTPException(404, f"No course page {course_id}/{slug}.")
    note = load_page(course_id, slug)
    if note is None:
        raise HTTPException(404, f"Notes for {slug!r} haven't been written yet.")
    return note


@router.post("/generate", response_model=NoteContent, dependencies=[Depends(require_content_access)])
async def generate_notes(request: NotesRequest, db: Session = Depends(get_db), _user=Depends(get_current_user_for_ai)):
    """Live generation path for the Maths Notes Creator agent (generate ->
    verify -> revise, see services/notes_service.py). Used to produce new
    topics for review before they're frozen into app/content/ like the
    Completing the Square sample.
    """
    try:
        return await generate_verified_notes(request, db)
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc
