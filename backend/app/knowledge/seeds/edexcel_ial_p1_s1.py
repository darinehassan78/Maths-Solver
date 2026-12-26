"""Knowledge-store seed notes for Edexcel International A Level Pure
Mathematics 1 (WMA11) and Statistics 1 (WST01).

Written from a read-through of the chapter "Summary of key points" pages of
the two Pearson student books below. Everything here is ORIGINAL wording:
the standard rules/formulae of the syllabus plus our own method steps,
pitfalls and worked numbers. No textbook prose, examples or exercises are
reproduced. Each note cites the book + chapter it maps to so it can be
traced or removed later.

Load into the database with `python -m app.knowledge.seed_textbooks`
(dry-run by default; add `--apply` to write).
"""

CURRICULUM = "Edexcel International A-Level"

_P1 = {
    "level": "Pure Mathematics 1 (WMA11)",
    "source_url": "isbn:9781292244792",
    "book": "Pearson Edexcel International A Level Mathematics: Pure Mathematics 1 Student Book",
}
_S1 = {
    "level": "Statistics 1 (WST01)",
    "source_url": "isbn:9781292245140",
    "book": "Pearson Edexcel International A Level Mathematics: Statistics 1 Student Book",
}


def _note(book: dict, chapter: str, topic: str, subtopic: str, rule: str, explanation: str) -> dict:
    return {
        "topic": topic,
        "subtopic": subtopic,
        "curriculum": CURRICULUM,
        "level": book["level"],
        "rule_or_method": rule,
        "worked_explanation": explanation,
        "source_url": book["source_url"],
        "source_title": f"{book['book']} — {chapter}",
        "confidence": 0.95,
    }


NOTES: list[dict] = [
    # ---------------- Pure Mathematics 1 ----------------
    _note(
        _P1, "Ch 1 Algebraic expressions", "Algebra", "Index laws (including negative and fractional indices)",
        r"Same base: multiply -> add powers ($a^m a^n = a^{m+n}$); divide -> subtract ($a^m \div a^n = a^{m-n}$); "
        r"power of a power -> multiply ($(a^m)^n = a^{mn}$); $(ab)^n = a^n b^n$. "
        r"$a^0 = 1$, $a^{-m} = 1/a^m$, $a^{1/m} = \sqrt[m]{a}$, $a^{n/m} = (\sqrt[m]{a})^n$.",
        r"Method: rewrite every root and every 'one over' as a power of the base first, then apply the laws. "
        r"For a fractional power, take the root first (smaller numbers), then the power. "
        r"Example: $8^{-2/3} = 1/(\sqrt[3]{8})^2 = 1/4$. "
        r"Exam habit (Edexcel 'show that ... can be written as $ax^p + bx^q$'): split a fraction over a single "
        r"power of $x$ term by term, e.g. $\frac{x^3 + 2}{\sqrt{x}} = x^{5/2} + 2x^{-1/2}$. "
        r"Pitfalls: $(2x)^3 \ne 2x^3$; a negative index does NOT make the number negative; laws only combine "
        r"powers of the SAME base.",
    ),
    _note(
        _P1, "Ch 1 Algebraic expressions", "Algebra", "Expanding brackets and factorising",
        r"Factorising reverses expanding. A quadratic expression is $ax^2 + bx + c$ with $a \ne 0$. "
        r"Difference of two squares: $x^2 - y^2 = (x + y)(x - y)$.",
        r"Method: always take out the highest common factor first, then look for difference of two squares, "
        r"then factorise the remaining quadratic (for $a \ne 1$, find two numbers multiplying to $ac$ and adding "
        r"to $b$, split the middle term, and factorise in pairs). "
        r"Example: $18x^2 - 32 = 2(9x^2 - 16) = 2(3x - 4)(3x + 4)$. "
        r"Check by expanding back. Pitfall: stopping after the common factor when the bracket still factorises.",
    ),
    _note(
        _P1, "Ch 1 Algebraic expressions", "Algebra", "Surds and rationalising the denominator",
        r"$\sqrt{ab} = \sqrt{a}\sqrt{b}$ and $\sqrt{a/b} = \sqrt{a}/\sqrt{b}$. To rationalise: for $1/\sqrt{a}$ "
        r"multiply top and bottom by $\sqrt{a}$; for $1/(a + \sqrt{b})$ multiply by $(a - \sqrt{b})$; for "
        r"$1/(a - \sqrt{b})$ multiply by $(a + \sqrt{b})$ (the conjugate).",
        r"Why the conjugate works: $(a + \sqrt{b})(a - \sqrt{b}) = a^2 - b$, a difference of two squares with no surd left. "
        r"Example: $\frac{2}{3 - \sqrt{5}} = \frac{2(3 + \sqrt{5})}{9 - 5} = \frac{3 + \sqrt{5}}{2}$. "
        r"Simplify surds by pulling out the largest square factor: $\sqrt{72} = \sqrt{36}\sqrt{2} = 6\sqrt{2}$. "
        r"Surd questions are typically marked 'do not use your calculator', and answers are expected in exact form, often 'in the form "
        r"$a + b\sqrt{c}$ where $a$, $b$ are integers'. Pitfall: $\sqrt{a + b} \ne \sqrt{a} + \sqrt{b}$.",
    ),
    _note(
        _P1, "Ch 2 Quadratics", "Quadratics", "Solving quadratic equations (factorising and the formula)",
        r"Rearrange to $ax^2 + bx + c = 0$, factorise, set each factor to zero. If it will not factorise, use "
        r"$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$ ($a \ne 0$).",
        r"Example: $2x^2 - 5x - 3 = 0 \Rightarrow (2x + 1)(x - 3) = 0 \Rightarrow x = -\tfrac12$ or $x = 3$. "
        r"Unless a decimal is asked for, leave formula answers in exact surd form, e.g. $x^2 - 4x + 1 = 0 \Rightarrow "
        r"x = 2 \pm \sqrt{3}$. Pitfalls: dividing both sides by $x$ (loses the root $x = 0$ — factorise instead); "
        r"sign errors in $-b$ when $b$ is negative; forgetting the equation must equal zero before factorising. "
        r"Disguised quadratics: substitute, e.g. $x^4 - 5x^2 + 4 = 0$ with $u = x^2$.",
    ),
    _note(
        _P1, "Ch 2 Quadratics", "Quadratics", "Completing the square and the turning point",
        r"$x^2 + bx = (x + \tfrac{b}{2})^2 - (\tfrac{b}{2})^2$; "
        r"$ax^2 + bx + c = a(x + \tfrac{b}{2a})^2 + (c - \tfrac{b^2}{4a})$. "
        r"If $f(x) = a(x + p)^2 + q$ then $y = f(x)$ has its turning point at $(-p, q)$.",
        r"Method when $a \ne 1$: factor $a$ out of the $x^2$ and $x$ terms only, complete the square inside, "
        r"then multiply back out. Example: $2x^2 - 12x + 5 = 2(x^2 - 6x) + 5 = 2[(x - 3)^2 - 9] + 5 = 2(x - 3)^2 - 13$, "
        r"so the turning point is $(3, -13)$, a minimum since $a > 0$. "
        r"Pitfalls: the sign flip — $(x - 3)^2$ gives $x = +3$; forgetting to multiply the subtracted square by $a$. "
        r"Uses: exact solutions, turning points, and the range of a quadratic function.",
    ),
    _note(
        _P1, "Ch 2 Quadratics", "Functions", "Functions: domain, range and roots",
        r"Domain = the set of allowed inputs; range = the set of resulting outputs. "
        r"Roots of $f$ are the values of $x$ for which $f(x) = 0$.",
        r"For a quadratic, get the range from the completed-square form: $f(x) = (x - 3)^2 + 1$, $x \in \mathbb{R}$, "
        r"has range $f(x) \ge 1$ because a square is never negative. Write ranges in terms of $f(x)$ (or $y$), "
        r"domains in terms of $x$. If the domain is restricted, check the endpoints AND whether the turning point "
        r"lies inside the domain. Pitfall: writing the range as '$x \ge 1$'.",
    ),
    _note(
        _P1, "Ch 2 Quadratics", "Quadratics", "The discriminant",
        r"For $ax^2 + bx + c$: $b^2 - 4ac > 0$ two distinct real roots; $= 0$ one repeated real root; "
        r"$< 0$ no real roots.",
        r"Typical Edexcel question: find $k$ so that an equation has equal / real / no real roots. "
        r"Example: $x^2 + kx + 9 = 0$ has equal roots $\Rightarrow k^2 - 36 = 0 \Rightarrow k = \pm 6$. "
        r"'Real roots' (no word 'distinct') means $b^2 - 4ac \ge 0$. When the condition gives a quadratic "
        r"inequality in $k$, solve it as a quadratic inequality (sketch, critical values). "
        r"Pitfalls: getting $a$, $b$, $c$ from an equation that is not yet in $= 0$ form; using $>$ when $\ge$ is needed. "
        r"Also used for tangency: a line meets a curve at exactly one point when the resulting quadratic has "
        r"discriminant 0.",
    ),
    _note(
        _P1, "Ch 3 Equations and inequalities", "Algebra", "Simultaneous equations (linear and linear-quadratic)",
        r"Linear pairs: elimination or substitution. One linear + one quadratic: rearrange the linear one and "
        r"substitute into the quadratic; up to two solution pairs. Solutions = intersection points of the graphs. "
        r"The discriminant of the resulting quadratic gives 2, 1 or 0 intersections.",
        r"Example: $y = x + 1$ and $x^2 + y^2 = 13$: $x^2 + (x + 1)^2 = 13 \Rightarrow x^2 + x - 6 = 0 \Rightarrow "
        r"x = 2$ or $x = -3$, giving $(2, 3)$ and $(-3, -2)$. "
        r"Always substitute back into the LINEAR equation to find the partner value, and present answers as "
        r"matched pairs. Pitfalls: substituting back into the quadratic (creates false extra pairs); "
        r"squaring a bracket wrongly, $(x + 1)^2 \ne x^2 + 1$.",
    ),
    _note(
        _P1, "Ch 3 Equations and inequalities", "Algebra", "Linear and quadratic inequalities",
        r"Quadratic inequality: rearrange to (expression) compared with 0, solve the equation for the critical "
        r"values, sketch the parabola, read off the required region. $f(x) < g(x)$ where the graph of $f$ is "
        r"below the graph of $g$.",
        r"Example: $x^2 - x - 6 > 0 \Rightarrow (x - 3)(x + 2) > 0$; the U-shaped graph is above the axis outside the "
        r"roots, so $x < -2$ or $x > 3$ (set notation: $\{x : x < -2\} \cup \{x : x > 3\}$). "
        r"For '< 0' the answer is the single interval between the roots, e.g. $-2 < x < 3$. "
        r"Linear inequalities: reverse the sign when multiplying or dividing by a negative. "
        r"Pitfalls: writing $-2 > x > 3$ (impossible); dividing by an expression that could be negative; "
        r"Edexcel may ask for set notation, so know $\cap$ (and) vs $\cup$ (or).",
    ),
    _note(
        _P1, "Ch 3 Equations and inequalities", "Coordinate Geometry", "Inequalities on graphs and regions",
        r"$y < f(x)$ is the region below the curve $y = f(x)$; $y > f(x)$ is above it. Strict inequalities "
        r"($<$, $>$) use a dotted boundary (not included); $\le$, $\ge$ use a solid boundary (included).",
        r"Method: draw each boundary (dotted or solid), test a point not on the line such as $(0, 0)$ to decide "
        r"which side satisfies it, and shade or label the required region (Edexcel usually asks you to label it R). "
        r"Pitfall: mixing up 'shade the wanted region' and 'shade the unwanted region' — follow the question's wording.",
    ),
    _note(
        _P1, "Ch 4 Graphs and transformations", "Functions", "Sketching cubic and reciprocal graphs; points of intersection",
        r"A root $p$ of $f$ means $y = f(x)$ meets the x-axis at $(p, 0)$. $y = k/x$ and $y = k/x^2$ have "
        r"asymptotes $x = 0$ and $y = 0$. The x-coordinates of the intersections of $y = f(x)$ and $y = g(x)$ "
        r"solve $f(x) = g(x)$.",
        r"Cubic sketch checklist: shape from the sign of the $x^3$ coefficient (positive: bottom-left to top-right), "
        r"x-intercepts from the factorised form, y-intercept from $x = 0$. A squared factor is a repeated root, "
        r"so the curve TOUCHES the axis there: $y = x^2(x - 3)$ touches at $(0, 0)$ and crosses at $(3, 0)$. "
        r"$y = k/x$ ($k > 0$) lies in quadrants 1 and 3; $y = k/x^2$ ($k > 0$) lies in quadrants 1 and 2. "
        r"Label all axis intercepts and asymptote equations. Number of intersections = number of real solutions "
        r"of $f(x) = g(x)$.",
    ),
    _note(
        _P1, "Ch 4 Graphs and transformations", "Functions", "Transformations of graphs",
        r"$f(x) + a$: translation by $\binom{0}{a}$. $f(x + a)$: translation by $\binom{-a}{0}$. "
        r"$af(x)$: vertical stretch, scale factor $a$. $f(ax)$: horizontal stretch, scale factor $1/a$. "
        r"$-f(x)$: reflection in the x-axis. $f(-x)$: reflection in the y-axis. Asymptotes move with the graph.",
        r"Rule of thumb: changes OUTSIDE the function act on $y$ the way you'd expect; changes INSIDE act on $x$ "
        r"the opposite way. Example: point $(4, 6)$ on $y = f(x)$ maps to $(2, 6)$ on $y = f(x + 2)$, to $(2, 6)$ "
        r"on $y = f(2x)$, and to $(4, 18)$ on $y = 3f(x)$. "
        r"Edexcel wording: 'translation by the vector $\binom{-2}{0}$', 'stretch parallel to the x-axis, scale factor "
        r"$\tfrac12$'. Pitfalls: moving $f(x + 2)$ right instead of left; giving scale factor 2 for $f(2x)$.",
    ),
    _note(
        _P1, "Ch 5 Straight line graphs", "Coordinate Geometry", "Gradient and equations of straight lines",
        r"$m = \frac{y_2 - y_1}{x_2 - x_1}$. Forms: $y = mx + c$ (gradient $m$, intercept $(0, c)$); "
        r"$ax + by + c = 0$ with integer $a$, $b$, $c$; point-gradient $y - y_1 = m(x - x_1)$.",
        r"Point-gradient is the quickest route to an equation. Example: gradient 3 through $(2, -1)$: "
        r"$y + 1 = 3(x - 2) \Rightarrow 3x - y - 7 = 0$. "
        r"When Edexcel says 'in the form $ax + by + c = 0$ where $a$, $b$ and $c$ are integers', clear all fractions "
        r"and give that exact form or lose the final mark. Pitfall: subtracting coordinates in inconsistent order.",
    ),
    _note(
        _P1, "Ch 5 Straight line graphs", "Coordinate Geometry", "Parallel and perpendicular lines, distance, intersections",
        r"Parallel lines have equal gradients. Perpendicular gradient: $-1/m$ (product of gradients $= -1$). "
        r"Distance: $d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$. Intersection of two lines: solve simultaneously.",
        r"Example: line through $(4, 1)$ perpendicular to $y = 2x + 1$: gradient $-\tfrac12$, so "
        r"$y - 1 = -\tfrac12(x - 4) \Rightarrow x + 2y - 6 = 0$. Distance $(1, 2)$ to $(4, 6)$ is $\sqrt{9 + 16} = 5$. "
        r"For areas of triangles on axes, find intercepts or use a perpendicular height; a right angle at a vertex "
        r"is shown by gradients multiplying to $-1$. Pitfall: taking the negative but not the reciprocal.",
    ),
    _note(
        _P1, "Ch 6 Trigonometric ratios", "Trigonometry", "The cosine rule",
        r"Missing side (two sides and the included angle): $a^2 = b^2 + c^2 - 2bc\cos A$. "
        r"Missing angle (three sides): $\cos A = \frac{b^2 + c^2 - a^2}{2bc}$.",
        r"Side $a$ is always opposite angle $A$. Example: $b = 5$, $c = 7$, $A = 60^\circ$: "
        r"$a^2 = 25 + 49 - 70 \times 0.5 = 39$, so $a = \sqrt{39} \approx 6.24$. "
        r"A negative cosine means an obtuse angle — that's fine. Pitfall: computing $(b^2 + c^2 - 2bc)\cos A$; "
        r"keep calculator in DEGREES for this chapter. Use cosine rule when you don't have a matching side–angle pair.",
    ),
    _note(
        _P1, "Ch 6 Trigonometric ratios", "Trigonometry", "The sine rule and the ambiguous case",
        r"Side: $\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C}$. Angle: $\frac{\sin A}{a} = \frac{\sin B}{b}$. "
        r"Because $\sin\theta = \sin(180^\circ - \theta)$, finding an angle can give two valid answers.",
        r"Use the sine rule when you know a side and its opposite angle. Ambiguous case: if $\sin B = 0.8$, then "
        r"$B = 53.1^\circ$ or $B = 126.9^\circ$; keep the obtuse option only if it plus the known angle is less "
        r"than $180^\circ$. Put the unknown on the TOP of the fraction. Pitfall: always giving only the calculator's "
        r"acute angle when the question hints at two triangles.",
    ),
    _note(
        _P1, "Ch 6 Trigonometric ratios", "Trigonometry", "Area of a triangle and solving triangle problems",
        r"Area $= \tfrac12 ab\sin C$, where $C$ is the angle between sides $a$ and $b$.",
        r"Example: sides 8 and 5 with included angle $30^\circ$: area $= \tfrac12 \times 8 \times 5 \times 0.5 = 10$. "
        r"For multi-step problems (bearings, quadrilaterals), sketch and label first, then decide: right angle -> "
        r"SOHCAHTOA; matching side–angle pair -> sine rule; otherwise -> cosine rule. Bearings are measured "
        r"clockwise from north, three figures. Keep full calculator accuracy until the final answer.",
    ),
    _note(
        _P1, "Ch 6 Trigonometric ratios", "Trigonometry", "Graphs of sine, cosine and tangent (and their transformations)",
        r"$y = \sin\theta$: period $360^\circ$, zeros at multiples of $180^\circ$, range $[-1, 1]$. "
        r"$y = \cos\theta$: period $360^\circ$, zeros at $90^\circ + 180^\circ n$, range $[-1, 1]$. "
        r"$y = \tan\theta$: period $180^\circ$, zeros at multiples of $180^\circ$, asymptotes at $90^\circ + 180^\circ n$.",
        r"Transformations follow the general rules: $y = \sin 2\theta$ halves the period to $180^\circ$; "
        r"$y = \cos(\theta + 30^\circ)$ shifts left by $30^\circ$; $y = 3\sin\theta$ has max 3. "
        r"Sketches should label the intercepts and max/min points within the given interval. P1 works in degrees "
        r"here; radians are introduced in Chapter 7.",
    ),
    _note(
        _P1, "Ch 7 Radians", "Trigonometry", "Radians, arc length, sector and segment area",
        r"$\pi$ rad $= 180^\circ$, so 1 rad $= 180^\circ/\pi$. One radian is the angle at the centre subtended by an "
        r"arc equal to the radius. With $\theta$ in radians: arc $l = r\theta$; sector area $A = \tfrac12 r^2\theta$; "
        r"segment area $= \tfrac12 r^2(\theta - \sin\theta)$.",
        r"Key conversions: $30^\circ = \pi/6$, $45^\circ = \pi/4$, $60^\circ = \pi/3$, $90^\circ = \pi/2$. "
        r"Example: $r = 6$, $\theta = \pi/3$: arc $= 2\pi$, sector $= 6\pi$, segment $= 18(\pi/3 - \sqrt3/2) = "
        r"6\pi - 9\sqrt3 \approx 3.26$. Perimeter of a sector $= 2r + r\theta$. "
        r"Pitfalls: using degrees in these formulae; calculator in DEG mode when evaluating $\sin\theta$ for the segment.",
    ),
    _note(
        _P1, "Ch 8 Differentiation", "Differentiation", "Gradient of a curve and differentiation from first principles",
        r"The gradient of a curve at a point is the gradient of the tangent there. "
        r"$f'(x) = \lim_{h \to 0} \frac{f(x + h) - f(x)}{h}$, also written $\frac{dy}{dx}$.",
        r"First-principles method (Edexcel 'prove from first principles'): write $f(x + h)$, expand, subtract "
        r"$f(x)$, divide every term by $h$, then let $h \to 0$ and say so explicitly. Example: $f(x) = x^2$: "
        r"$\frac{(x + h)^2 - x^2}{h} = 2x + h \to 2x$ as $h \to 0$. "
        r"Pitfall: setting $h = 0$ before cancelling (gives 0/0) or omitting the limit statement.",
    ),
    _note(
        _P1, "Ch 8 Differentiation", "Differentiation", "Differentiating powers of x (including roots and fractions)",
        r"If $y = ax^n$ then $\frac{dy}{dx} = anx^{n-1}$ for all real $n$. Differentiate sums and differences term "
        r"by term. Quadratic: $y = ax^2 + bx + c \Rightarrow \frac{dy}{dx} = 2ax + b$.",
        r"Always rewrite as powers of $x$ first. Example: $y = 4\sqrt{x} - \frac{3}{x^2} = 4x^{1/2} - 3x^{-2}$, "
        r"so $\frac{dy}{dx} = 2x^{-1/2} + 6x^{-3}$. Expand brackets and split fractions before differentiating — "
        r"there is no product or quotient rule in P1. Pitfalls: $\frac{1}{x} = x^{-1}$ differentiates to $-x^{-2}$; "
        r"constants differentiate to 0; subtract 1 from a negative power carefully ($-2 - 1 = -3$).",
    ),
    _note(
        _P1, "Ch 8 Differentiation", "Differentiation", "Tangents, normals and the second derivative",
        r"Tangent at $(a, f(a))$: $y - f(a) = f'(a)(x - a)$. Normal: $y - f(a) = -\frac{1}{f'(a)}(x - a)$. "
        r"Differentiating twice gives $f''(x)$ or $\frac{d^2y}{dx^2}$.",
        r"Example: $y = x^3 - 2x$ at $x = 1$: $y = -1$, $\frac{dy}{dx} = 3x^2 - 2 = 1$. Tangent: $y = x - 2$. "
        r"Normal (gradient $-1$): $y = -x$. Steps: find $y$ at the point, find the gradient by substituting into "
        r"$\frac{dy}{dx}$, then point-gradient form. Pitfall: substituting $x$ into $y$ instead of $\frac{dy}{dx}$ "
        r"for the gradient, or using the tangent gradient for the normal.",
    ),
    _note(
        _P1, "Ch 9 Integration", "Integration", "Indefinite integration of powers of x and finding the constant",
        r"$\int kx^n\,dx = \frac{k}{n + 1}x^{n+1} + c$, $n \ne -1$. Integrate term by term; "
        r"$\int f'(x)\,dx = f(x) + c$. To find $c$: integrate, substitute a known point, solve.",
        r"Example: $f'(x) = 6x^2 - 4x$ and $f(1) = 5$: $f(x) = 2x^3 - 2x^2 + c$, and $2 - 2 + c = 5$ gives "
        r"$c = 5$. Rewrite roots and fractions as powers first, e.g. $\int \frac{3}{\sqrt{x}}\,dx = \int 3x^{-1/2}\,dx "
        r"= 6x^{1/2} + c$. Pitfalls: forgetting $+c$ (loses a mark on Edexcel); dividing by the old power instead of the "
        r"new one. Note: P1 covers INDEFINITE integration only — definite integrals and areas are in Pure 2 (WMA12).",
    ),
    # ---------------- Statistics 1 ----------------
    _note(
        _S1, "Ch 1 Mathematical modelling", "Statistics", "Mathematical models and the modelling cycle",
        r"A mathematical model simplifies a real-world situation. The modelling cycle: recognise the real problem; "
        r"devise a model; use it to predict; collect experimental data; compare data with predictions; use "
        r"statistical tests to judge the fit; refine the model.",
        r"Advantages: quick and cheap, allow predictions, improve understanding, can vary conditions. "
        r"Disadvantages: simplifying assumptions can make it inaccurate, may only hold under certain conditions. "
        r"Edexcel asks for these stages or for 'one advantage and one disadvantage' in context — always refer to "
        r"the situation in the question rather than a generic phrase.",
    ),
    _note(
        _S1, "Ch 2 Measures of location and spread", "Statistics", "Types of data and measures of central tendency",
        r"Mode/modal class = most frequent; median = middle value in order; mean $\bar{x} = \frac{\sum x}{n}$, "
        r"or $\frac{\sum fx}{\sum f}$ from a frequency table. Combined mean of two sets: "
        r"$\frac{n_1\bar{x}_1 + n_2\bar{x}_2}{n_1 + n_2}$.",
        r"Data types: qualitative vs quantitative; discrete vs continuous. For grouped data use class mid-points "
        r"(so the mean is an estimate). Example of combining: 10 values with mean 12 and 15 values with mean 8 "
        r"give $(120 + 120)/25 = 9.6$. Choosing a measure: mode for qualitative data, median when there are "
        r"extreme values/outliers, mean when all values matter and data are roughly symmetric.",
    ),
    _note(
        _S1, "Ch 2 Measures of location and spread", "Statistics", "Quartiles, percentiles, range and IQR",
        r"Discrete data, Edexcel rule: lower quartile — compute $n/4$; if a whole number, take halfway between that "
        r"value and the next; if not, round UP and take that value. Upper quartile — same with $3n/4$. "
        r"Range = largest − smallest; IQR $= Q_3 - Q_1$; interpercentile range = difference between two percentiles.",
        r"Example: $n = 15$: $n/4 = 3.75$ -> 4th value; $3n/4 = 11.25$ -> 12th value. $n = 20$: $n/4 = 5$ -> mean of "
        r"the 5th and 6th values. Grouped continuous data: use linear interpolation within the class, e.g. "
        r"$Q_1 = L + \frac{(n/4 - F)}{f} \times w$ where $L$ is the lower class boundary, $F$ the cumulative frequency "
        r"before the class, $f$ the class frequency, $w$ the class width — use $n/4$ directly (no rounding rule) "
        r"for grouped data. Pitfall: using class limits instead of boundaries when data are rounded.",
    ),
    _note(
        _S1, "Ch 2 Measures of location and spread", "Statistics", "Variance and standard deviation",
        r"Variance $\sigma^2 = \frac{\sum(x - \bar{x})^2}{n} = \frac{\sum x^2}{n} - \bar{x}^2 = \frac{S_{xx}}{n}$, with "
        r"$S_{xx} = \sum x^2 - \frac{(\sum x)^2}{n}$. Standard deviation is its square root. Frequency table: "
        r"$\sigma^2 = \frac{\sum fx^2}{\sum f} - (\frac{\sum fx}{\sum f})^2$.",
        r"Example: data 2, 4, 6, 8: $\sum x = 20$, $\sum x^2 = 120$, $n = 4$, so $\sigma^2 = 30 - 25 = 5$, "
        r"$\sigma = \sqrt5 \approx 2.24$. Edexcel S1 divides by $n$ (not $n - 1$) — use the $\sigma_x$ key on the "
        r"calculator, not $s_x$. Pitfalls: $\frac{\sum x^2}{n} - \bar{x}^2$, NOT $\frac{(\sum x)^2}{n}$; "
        r"forgetting the square root when SD is asked for.",
    ),
    _note(
        _S1, "Ch 2 Measures of location and spread", "Statistics", "Coding data",
        r"If $y = \frac{x - a}{b}$ then $\bar{y} = \frac{\bar{x} - a}{b}$ and $\sigma_y = \frac{\sigma_x}{b}$. "
        r"Adding/subtracting changes location only; multiplying/dividing changes both location and spread.",
        r"Decode by reversing: $\bar{x} = b\bar{y} + a$, $\sigma_x = b\sigma_y$, variance scales by $b^2$. "
        r"Example: $y = \frac{x - 50}{10}$ with $\bar{y} = 2.3$, $\sigma_y = 1.4$ gives $\bar{x} = 73$, $\sigma_x = 14$. "
        r"Pitfall: subtracting $a$ from the standard deviation — shifts never change spread.",
    ),
    _note(
        _S1, "Ch 3 Representations of data", "Statistics", "Outliers and cleaning data",
        r"A common outlier rule: any value above $Q_3 + k(Q_3 - Q_1)$ or below $Q_1 - k(Q_3 - Q_1)$; Edexcel "
        r"states $k$ in the question (often 1.5). Removing anomalies is called cleaning the data.",
        r"Example: $Q_1 = 20$, $Q_3 = 30$, $k = 1.5$: fences at $20 - 15 = 5$ and $30 + 15 = 45$. "
        r"Only remove a value if it is an error or impossible in context; a genuine extreme value is kept. "
        r"Pitfall: using $k \times Q_3$ instead of $k \times \text{IQR}$.",
    ),
    _note(
        _S1, "Ch 3 Representations of data", "Statistics", "Histograms and frequency density",
        r"In a histogram the AREA of each bar is proportional to frequency: area $= k \times$ frequency. "
        r"Usually frequency density $=$ frequency $\div$ class width. Joining the mid-points of bar tops gives a "
        r"frequency polygon.",
        r"Example: class 10–20 with frequency 30 has frequency density 3. Use class BOUNDARIES for widths "
        r"(e.g. 70–89 to the nearest minute has width 20, from 69.5 to 89.5). If the scale is unusual, find $k$ "
        r"from a bar you know, then reuse it. Estimate a frequency in part of a class by taking that fraction of "
        r"the bar's area. Pitfall: plotting frequency (not density) on the vertical axis for unequal classes.",
    ),
    _note(
        _S1, "Ch 3 Representations of data", "Statistics", "Stem and leaf diagrams, box plots and comparing data",
        r"Stem and leaf diagrams show the shape and let you read quartiles; back-to-back versions compare two sets. "
        r"Box plots show min, $Q_1$, median, $Q_3$, max and outliers (plotted separately). "
        r"Compare data sets using one measure of location AND one measure of spread.",
        r"Stem and leaf: always include a key (e.g. 3|5 means 35). Box plot with outliers: whiskers go to the "
        r"most extreme values that are NOT outliers; mark outliers with crosses. "
        r"Comparison answers must be in context: e.g. 'the median time for group A is higher, so A were generally "
        r"slower; A's IQR is smaller, so A's times were more consistent'. Use median/IQR when outliers exist, "
        r"mean/SD otherwise.",
    ),
    _note(
        _S1, "Ch 3 Representations of data", "Statistics", "Skewness",
        r"Skew can be judged from quartiles ($Q_3 - Q_2$ vs $Q_2 - Q_1$), box-plot shape, the order of mean/median/mode, "
        r"or the coefficient $\frac{3(\text{mean} - \text{median})}{\text{standard deviation}}$ (larger magnitude "
        r"= more skewed).",
        r"Positive skew: $Q_3 - Q_2 > Q_2 - Q_1$, mean > median > mode, long tail to the right. Negative skew is "
        r"the reverse; symmetric when they're equal. Example: mean 20, median 22, SD 4 gives $3(20 - 22)/4 = -1.5$, "
        r"negative skew. State which evidence you used, as Edexcel awards the mark for a justified answer.",
    ),
    _note(
        _S1, "Ch 4 Probability", "Probability", "Venn diagrams and set notation",
        r"$A \cap B$ = A and B (intersection); $A \cup B$ = A or B or both (union); $A'$ = not A (complement). "
        r"Venn regions can hold frequencies or probabilities. Addition rule: "
        r"$P(A \cup B) = P(A) + P(B) - P(A \cap B)$.",
        r"Method: fill the Venn diagram from the INSIDE out — intersection first, then the rest of each set, "
        r"then the outside region so the total is 1 (or $n$). Example: $P(A) = 0.5$, $P(B) = 0.4$, "
        r"$P(A \cap B) = 0.15$ gives regions 0.35, 0.15, 0.25 and outside 0.25. "
        r"Read compound notation carefully, e.g. $A' \cap B$ is 'in B but not A'.",
    ),
    _note(
        _S1, "Ch 4 Probability", "Probability", "Mutually exclusive and independent events",
        r"Mutually exclusive: $P(A \cap B) = 0$, so $P(A \cup B) = P(A) + P(B)$. Independent: "
        r"$P(A \cap B) = P(A)P(B)$, equivalently $P(A|B) = P(A)$ or $P(B|A) = P(B)$.",
        r"To TEST independence, compute both sides and compare: $P(A) = 0.3$, $P(B) = 0.5$, $P(A \cap B) = 0.15 = "
        r"0.3 \times 0.5$, so independent. Write a conclusion sentence. Pitfall: confusing the two ideas — "
        r"mutually exclusive events with non-zero probabilities are never independent (one happening rules the other out).",
    ),
    _note(
        _S1, "Ch 4 Probability", "Probability", "Conditional probability and tree diagrams",
        r"$P(A|B) = \frac{P(A \cap B)}{P(B)}$. Multiplication rule: $P(A \cap B) = P(A|B)P(B) = P(B|A)P(A)$. "
        r"Tree diagrams show successive events: multiply along branches, add between outcomes.",
        r"Example: $P(A \cap B) = 0.12$, $P(B) = 0.4$ gives $P(A|B) = 0.3$. On a tree, second-stage branches are "
        r"conditional probabilities; each set of branches from one point sums to 1. For 'given that' questions "
        r"from a tree: $P(\text{first}|\text{second}) = \frac{P(\text{both})}{P(\text{second})}$, where the bottom "
        r"adds every path leading to the 'second' outcome. With Venn diagrams, the condition restricts you to "
        r"the given set's region. Pitfall: dividing by the wrong event.",
    ),
    _note(
        _S1, "Ch 5 Correlation and regression", "Regression", "Summary statistics and the least squares regression line",
        r"$S_{xx} = \sum x^2 - \frac{(\sum x)^2}{n}$, $S_{yy} = \sum y^2 - \frac{(\sum y)^2}{n}$, "
        r"$S_{xy} = \sum xy - \frac{\sum x\sum y}{n}$. Regression of $y$ on $x$: $y = a + bx$ with "
        r"$b = \frac{S_{xy}}{S_{xx}}$ and $a = \bar{y} - b\bar{x}$.",
        r"Example: $n = 5$, $\sum x = 20$, $\sum y = 40$, $\sum x^2 = 100$, $\sum xy = 180$: $S_{xx} = 20$, "
        r"$S_{xy} = 20$, $b = 1$, $a = 8 - 4 = 4$, so $y = 4 + x$. The line passes through $(\bar{x}, \bar{y})$. "
        r"Interpret $b$ in context ('each extra hour adds about 1 mark'). Edexcel writes $y = a + bx$ (not "
        r"$y = mx + c$) and gives these formulae in the formula booklet. Pitfall: swapping $S_{xx}$ and $S_{yy}$.",
    ),
    _note(
        _S1, "Ch 5 Correlation and regression", "Regression", "Explanatory/response variables, interpolation, extrapolation and coding",
        r"The independent (explanatory) variable is set or controlled and goes on the x-axis; the dependent "
        r"(response) variable goes on the y-axis. Interpolation (inside the data range) is reliable; extrapolation "
        r"(outside it) may not be. For coded data, substitute the codes into the coded line to recover the original.",
        r"Example of decoding: with $p = \frac{x - 10}{2}$, $q = y - 50$ and coded line $q = 3 + 4p$: "
        r"$y - 50 = 3 + 4\cdot\frac{x - 10}{2} = 3 + 2x - 20$, so $y = 33 + 2x$. "
        r"When asked 'is this estimate reliable?', say whether it's interpolation or extrapolation AND mention "
        r"the strength of correlation.",
    ),
    _note(
        _S1, "Ch 5 Correlation and regression", "Regression", "Product moment correlation coefficient (PMCC)",
        r"$r = \frac{S_{xy}}{\sqrt{S_{xx}S_{yy}}}$, with $-1 \le r \le 1$. $r = 1$ perfect positive, $r = -1$ perfect "
        r"negative, $r = 0$ no LINEAR correlation. $r$ is unaffected by coding.",
        r"Example: $S_{xx} = 20$, $S_{yy} = 25$, $S_{xy} = 18$ gives $r = 18/\sqrt{500} \approx 0.805$, strong "
        r"positive linear correlation. Interpret in context and remember correlation is not causation. "
        r"Pitfalls: $r = 0$ does not mean no relationship (could be non-linear); an answer outside $[-1, 1]$ means "
        r"an arithmetic error.",
    ),
    _note(
        _S1, "Ch 6 Discrete random variables", "Statistics", "Probability distributions and the cumulative distribution function",
        r"A discrete random variable $X$ takes values $x$ with $P(X = x)$; all probabilities sum to 1: "
        r"$\sum P(X = x) = 1$. Cumulative distribution function $F(x) = P(X \le x)$.",
        r"Example: $P(X = x) = kx$ for $x = 1, 2, 3, 4$: $k(1 + 2 + 3 + 4) = 1$, so $k = 0.1$. "
        r"Then $F(2) = 0.1 + 0.2 = 0.3$. Get single probabilities back from $F$ by subtracting: "
        r"$P(X = 3) = F(3) - F(2)$. Watch inequality wording: $P(X < 3) = F(2)$ for integer-valued $X$.",
    ),
    _note(
        _S1, "Ch 6 Discrete random variables", "Statistics", "Expectation and variance of a discrete random variable",
        r"$E(X) = \sum xP(X = x)$; $Var(X) = E(X^2) - [E(X)]^2$ with $E(X^2) = \sum x^2P(X = x)$. "
        r"$E(aX + b) = aE(X) + b$; $Var(aX + b) = a^2Var(X)$.",
        r"Example: $E(X) = 2$, $Var(X) = 3$: $E(5 - 2X) = 5 - 4 = 1$ and $Var(5 - 2X) = (-2)^2 \times 3 = 12$. "
        r"Pitfalls: $E(X^2) \ne [E(X)]^2$; the $+b$ disappears from the variance; a negative $a$ still gives a "
        r"positive variance because it is squared. Lay out a table with rows $x$, $P(X = x)$, $xP$, $x^2P$.",
    ),
    _note(
        _S1, "Ch 6 Discrete random variables", "Statistics", "Discrete uniform distribution",
        r"Conditions: $X$ takes $n$ distinct values, each equally likely. For $X$ uniform on $1, 2, \dots, n$: "
        r"$E(X) = \frac{n + 1}{2}$, $Var(X) = \frac{(n + 1)(n - 1)}{12}$.",
        r"Example: a fair six-sided die: $E(X) = 3.5$, $Var(X) = \frac{7 \times 5}{12} = \frac{35}{12}$. "
        r"If the values are not $1..n$ (e.g. $2, 4, \dots, 12$), write $Y = 2X$ and use the $E(aX + b)$, "
        r"$Var(aX + b)$ rules, or compute directly from the table.",
    ),
    _note(
        _S1, "Ch 7 The normal distribution", "Normal Distribution", "The standard normal distribution and symmetry",
        r"$Z \sim N(0, 1^2)$; total area under the curve is 1; symmetric about 0 so $P(Z < 0) = P(Z > 0) = 0.5$. "
        r"$\Phi(a) = P(Z \le a)$. $P(Z > a) = 1 - \Phi(a)$; $P(Z < -a) = 1 - \Phi(a)$; $P(Z > -a) = \Phi(a)$.",
        r"Example: $P(Z < -1.2) = 1 - \Phi(1.2) = 1 - 0.8849 = 0.1151$. Always sketch the bell curve and shade "
        r"the required area before using the table. For a continuous distribution $P(Z < a) = P(Z \le a)$. "
        r"Edexcel provides $\Phi$ tables in the formula booklet; look up to 2 d.p. of $z$.",
    ),
    _note(
        _S1, "Ch 7 The normal distribution", "Normal Distribution", "Standardising: probabilities for X ~ N(mu, sigma^2)",
        r"$X \sim N(\mu, \sigma^2)$ — the second parameter is the VARIANCE. Standardise with $Z = \frac{X - \mu}{\sigma}$.",
        r"Example: $X \sim N(50, 16)$, so $\sigma = 4$: $P(X > 56) = P(Z > 1.5) = 1 - 0.9332 = 0.0668$. "
        r"Between two values: $P(a < X < b) = \Phi(z_b) - \Phi(z_a)$. Pitfall: dividing by 16 instead of 4. "
        r"Rough check: about 68% within 1 SD, 95% within 2 SD, 99.7% within 3 SD of the mean.",
    ),
    _note(
        _S1, "Ch 7 The normal distribution", "Normal Distribution", "Inverse normal and finding an unknown mean or standard deviation",
        r"Given a probability, find $z$ from the table (or percentage-points table), then use "
        r"$\frac{x - \mu}{\sigma} = z$. Two conditions give two equations to solve simultaneously for $\mu$ and $\sigma$.",
        r"Example: $X \sim N(\mu, 9)$ with $P(X < 40) = 0.9$: $z = 1.2816$, so $\frac{40 - \mu}{3} = 1.2816$ and "
        r"$\mu \approx 36.16$. If the probability is below 0.5 the $z$-value is NEGATIVE — use symmetry and put the "
        r"minus sign in. For unknown $\mu$ and $\sigma$: form $\mu + z_1\sigma = x_1$, $\mu + z_2\sigma = x_2$ and "
        r"subtract. Use the 4-d.p. percentage-points values (e.g. 1.6449, 1.9600, 2.3263) where they apply.",
    ),
]
