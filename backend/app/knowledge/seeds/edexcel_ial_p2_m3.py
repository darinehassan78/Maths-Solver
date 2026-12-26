"""Knowledge-store seed notes for Edexcel International A Level Pure
Mathematics 2-4 (WMA12-14) and Mechanics 1-3 (WME01-03).

Written from a read-through of each chapter's "Summary of key points" page in
the Pearson student books below. Everything here is ORIGINAL wording: the
standard results of the syllabus plus our own method steps, pitfalls and
worked numbers. No textbook prose, examples or exercises are reproduced.
Each note cites the book + chapter it maps to.

Load with `python -m app.knowledge.seed_textbooks --chapters P2:1-8 --apply`
(see that module for the book codes).
"""

CURRICULUM = "Edexcel International A-Level"


def _book(level: str, isbn: str, title: str) -> dict:
    return {"level": level, "source_url": f"isbn:{isbn}", "book": f"Pearson Edexcel International A Level Mathematics: {title} Student Book"}


_P2 = _book("Pure Mathematics 2 (WMA12)", "9781292244853", "Pure Mathematics 2")
_P3 = _book("Pure Mathematics 3 (WMA13)", "9781292244921", "Pure Mathematics 3")
_P4 = _book("Pure Mathematics 4 (WMA14)", "9781292245126", "Pure Mathematics 4")
_M1 = _book("Mechanics 1 (WME01)", "9781292244679", "Mechanics 1")
_M2 = _book("Mechanics 2 (WME02)", "9781292244761", "Mechanics 2")
_M3 = _book("Mechanics 3 (WME03)", "9781292244815", "Mechanics 3")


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
    # ======================= Pure Mathematics 2 =======================
    _note(_P2, "Ch 1 Algebraic methods", "Algebra", "Algebraic fractions, polynomial division, factor and remainder theorems",
          r"Simplify a fraction by factorising top and bottom and cancelling common factors. Divide a polynomial by "
          r"$(x \pm p)$ with long division. Factor theorem: $f(p) = 0 \iff (x - p)$ is a factor; more generally "
          r"$f(\tfrac{b}{a}) = 0 \iff (ax - b)$ is a factor. Remainder theorem: dividing $f(x)$ by $(ax - b)$ leaves "
          r"remainder $f(\tfrac{b}{a})$.",
          r"Method to factorise a cubic: test small integer values ($\pm1, \pm2, \dots$, divisors of the constant) "
          r"until $f(p) = 0$, divide by $(x - p)$, then factorise the quadratic quotient. Example: "
          r"$f(x) = x^3 - 2x^2 - 5x + 6$, $f(1) = 0$, so $f(x) = (x - 1)(x^2 - x - 6) = (x - 1)(x - 3)(x + 2)$. "
          r"To find unknown coefficients, substitute the given root/remainder conditions to get simultaneous "
          r"equations. Pitfall: the remainder for $(2x - 1)$ is $f(\tfrac12)$, not $f(1)$ or $f(-\tfrac12)$."),
    _note(_P2, "Ch 1 Algebraic methods", "Proof", "Mathematical proof: deduction, identities, exhaustion, counter-example",
          r"Proof by deduction: start from known facts/definitions and use logical steps to reach the result. "
          r"To prove an identity ($\equiv$), start from ONE side and manipulate it into the other. Proof by "
          r"exhaustion: split into cases that cover every possibility and prove each. Disproof: one counter-example "
          r"is enough.",
          r"A good proof states assumptions, shows every step, covers all cases and ends with a concluding statement. "
          r"Standard forms: even $= 2n$, odd $= 2n + 1$, consecutive integers $n, n + 1$. Example by exhaustion: "
          r"$n^2 + n$ is even, since if $n$ is even both terms are even, and if $n$ is odd both are odd and their sum is "
          r"even. Completing the square proves inequalities such as $x^2 - 6x + 10 > 0$ because $(x - 3)^2 + 1 \ge 1$. "
          r"Pitfall: checking a few numbers is NOT a proof."),
    _note(_P2, "Ch 2 Coordinate geometry in the (x, y) plane", "Coordinate Geometry", "Midpoints, perpendicular bisectors and the equation of a circle",
          r"Midpoint of $(x_1, y_1), (x_2, y_2)$: $(\tfrac{x_1 + x_2}{2}, \tfrac{y_1 + y_2}{2})$. The perpendicular bisector "
          r"of $AB$ passes through the midpoint with gradient $-1/m_{AB}$. Circle centre $(a, b)$, radius $r$: "
          r"$(x - a)^2 + (y - b)^2 = r^2$. Expanded form $x^2 + y^2 + 2fx + 2gy + c = 0$ has centre $(-f, -g)$ and radius "
          r"$\sqrt{f^2 + g^2 - c}$.",
          r"To find the centre and radius from the expanded form, complete the square in $x$ and in $y$: "
          r"$x^2 + y^2 - 6x + 4y - 12 = 0 \Rightarrow (x - 3)^2 + (y + 2)^2 = 25$, centre $(3, -2)$, radius 5. "
          r"A point is inside, on or outside the circle according to whether its distance from the centre is less than, "
          r"equal to or greater than $r$. Pitfall: the signs flip: $(x - 3)^2$ means centre $x = 3$."),
    _note(_P2, "Ch 2 Coordinate geometry in the (x, y) plane", "Coordinate Geometry", "Lines and circles: intersections, tangents, chords and triangles",
          r"Substitute the line into the circle to get a quadratic: discriminant $> 0$ two intersections, $= 0$ tangent, "
          r"$< 0$ no intersection. A tangent is perpendicular to the radius at the point of contact. The perpendicular "
          r"bisector of a chord passes through the centre. The angle in a semicircle is $90°$: if $\angle PRQ = 90°$, then "
          r"$R$ lies on the circle with diameter $PQ$.",
          r"Tangent at $P$: gradient of radius $CP$ is $m$, so the tangent has gradient $-1/m$ through $P$. Circle through "
          r"three points: find the perpendicular bisectors of two chords; they meet at the centre. Example: for a "
          r"triangle with a right angle at $R$, the hypotenuse $PQ$ is a diameter, so the centre is its midpoint. "
          r"Pitfall: when using the discriminant, rearrange to $ax^2 + bx + c = 0$ first."),
    _note(_P2, "Ch 3 Exponentials and logarithms", "Logarithms and Exponentials", "Logarithms, their laws, solving equations and change of base",
          r"$\log_a n = x \iff a^x = n$ ($a > 0, a \ne 1$). Laws: $\log_a x + \log_a y = \log_a xy$, "
          r"$\log_a x - \log_a y = \log_a \tfrac{x}{y}$, $\log_a x^k = k\log_a x$; special cases $\log_a 1 = 0$, "
          r"$\log_a a = 1$, $\log_a \tfrac1x = -\log_a x$. Change of base: $\log_a x = \dfrac{\log_b x}{\log_b a}$, "
          r"and $\log_a b = \dfrac{1}{\log_b a}$.",
          r"To solve $a^x = b$, take logs: $x = \dfrac{\log b}{\log a}$; e.g. $3^x = 20 \Rightarrow x = 2.73$ (3 s.f.). "
          r"Equations like $5^{2x} - 7(5^x) + 12 = 0$ are quadratics in $y = 5^x$: $y = 3$ or $4$. With several logs, "
          r"combine them into ONE log first, then convert to exponential form. Graphs: $y = a^x$ passes through $(0, 1)$ "
          r"with asymptote $y = 0$. Pitfall: $\log(x + y) \ne \log x + \log y$; reject solutions that make a log's "
          r"argument non-positive."),
    _note(_P2, "Ch 4 The binomial expansion", "Algebra", "Pascal's triangle, nCr and the binomial expansion",
          r"Row $n$ of Pascal's triangle (counting from row 0) gives the coefficients of $(a + b)^n$. "
          r"$n! = n(n-1)\cdots 1$ and $\binom{n}{r} = {}^nC_r = \dfrac{n!}{r!(n - r)!}$. "
          r"$(a + b)^n = a^n + \binom n1 a^{n-1}b + \binom n2 a^{n-2}b^2 + \dots + b^n$ for $n \in \mathbb{N}$; general term "
          r"$\binom nr a^{n-r}b^r$.",
          r"Method for one coefficient: write the general term, collect powers of $x$, and choose $r$. Example: the "
          r"$x^3$ coefficient in $(2 + 3x)^5$ is $\binom53 2^2 3^3 = 10 \times 4 \times 27 = 1080$. Estimation: if $x$ is "
          r"small, the first few terms approximate the value, e.g. $1.02^8 = (1 + 0.02)^8 \approx 1 + 0.16 + 0.0112 = 1.1712$. "
          r"Pitfall: forgetting to raise the coefficient: the term is $(3x)^3 = 27x^3$, not $3x^3$."),
    _note(_P2, "Ch 5 Sequences and series", "Sequences and Series", "Arithmetic and geometric sequences and series, sum to infinity",
          r"Arithmetic: $u_n = a + (n - 1)d$, $S_n = \tfrac n2(2a + (n - 1)d) = \tfrac n2(a + l)$. Geometric: $u_n = ar^{n-1}$, "
          r"$S_n = \dfrac{a(1 - r^n)}{1 - r} = \dfrac{a(r^n - 1)}{r - 1}$ ($r \ne 1$). A geometric series converges iff "
          r"$|r| < 1$, with $S_\infty = \dfrac{a}{1 - r}$.",
          r"Two conditions give two equations: e.g. $u_3 = 12$, $u_6 = 96$ gives $r^3 = 8$, so $r = 2, a = 3$. Questions "
          r"asking 'the least $n$ such that $S_n > k$' lead to an inequality solved with logs; dividing by $\log r$ with "
          r"$r < 1$ reverses the inequality. Modelling: savings growing by a fixed % form a geometric series; amounts "
          r"rising by a fixed amount form an arithmetic one. Pitfall: in $u_n$ the power is $n - 1$, not $n$."),
    _note(_P2, "Ch 5 Sequences and series", "Sequences and Series", "Sigma notation, recurrence relations and types of sequence",
          r"$\sum_{r=1}^{n} f(r)$ means $f(1) + f(2) + \dots + f(n)$. A recurrence relation $u_{n+1} = f(u_n)$ with $u_1$ "
          r"defines each term from the one before. A sequence is increasing if $u_{n+1} > u_n$ for all $n$, decreasing if "
          r"$u_{n+1} < u_n$, and periodic with order $k$ if $u_{n+k} = u_n$.",
          r"To evaluate a sigma sum, identify it as arithmetic or geometric and find $a$, $d$ or $r$ and the number of "
          r"terms (upper limit minus lower limit plus 1). Example: $\sum_{r=1}^{20}(3r + 2)$ is arithmetic with $a = 5$, "
          r"$l = 62$, $n = 20$: sum $= 10 \times 67 = 670$. For recurrence relations with an unknown constant, form an "
          r"equation from a given term. Pitfall: $\sum_{r=5}^{10}$ has 6 terms, not 5."),
    _note(_P2, "Ch 6 Trigonometric identities and equations", "Trigonometry", "Angles in four quadrants, exact values and trig identities",
          r"Use the acute angle with the $x$-axis and the CAST diagram for signs: $\sin(180° - \theta) = \sin\theta$, "
          r"$\cos(180° - \theta) = -\cos\theta$, $\tan(180° + \theta) = \tan\theta$, $\cos(360° - \theta) = \cos\theta$. "
          r"Exact values: $\sin30° = \tfrac12$, $\cos30° = \tfrac{\sqrt3}{2}$, $\tan30° = \tfrac{1}{\sqrt3}$, "
          r"$\sin45° = \cos45° = \tfrac{\sqrt2}{2}$, $\tan60° = \sqrt3$. Identities: $\sin^2\theta + \cos^2\theta \equiv 1$, "
          r"$\tan\theta \equiv \dfrac{\sin\theta}{\cos\theta}$.",
          r"To prove an identity, rewrite $\tan$ as $\sin/\cos$ and use $\sin^2 + \cos^2 = 1$ to replace one ratio. "
          r"Example: $\dfrac{1 - \cos^2\theta}{\sin\theta\cos\theta} = \dfrac{\sin^2\theta}{\sin\theta\cos\theta} = \tan\theta$. "
          r"Pitfall: $\sin^2\theta$ means $(\sin\theta)^2$, not $\sin(\theta^2)$."),
    _note(_P2, "Ch 6 Trigonometric identities and equations", "Trigonometry", "Solving trigonometric equations in an interval",
          r"Solutions to $\sin\theta = k$ or $\cos\theta = k$ exist only for $-1 \le k \le 1$; $\tan\theta = p$ always has "
          r"solutions. The calculator gives the principal value: $\sin^{-1}$ and $\tan^{-1}$ in $[-90°, 90°]$, $\cos^{-1}$ in "
          r"$[0°, 180°]$. Find the other solutions from symmetry: $\sin$: $180° - \alpha$; $\cos$: $360° - \alpha$; $\tan$: "
          r"add $180°$.",
          r"For $\sin(2\theta + 30°) = \tfrac12$ in $0 \le \theta < 360°$, solve for $X = 2\theta + 30°$ in the ADJUSTED "
          r"interval $30° \le X < 750°$: $X = 30°, 150°, 390°, 510°$, so $\theta = 0°, 60°, 180°, 240°$. Quadratics: "
          r"$2\sin^2 x - \sin x - 1 = 0 \Rightarrow (2\sin x + 1)(\sin x - 1) = 0$. Use $\sin^2 = 1 - \cos^2$ to get a "
          r"single ratio. Pitfall: dividing by $\cos x$ (or $\sin x$) loses the solutions where it is zero: factorise instead."),
    _note(_P2, "Ch 7 Differentiation", "Differentiation", "Increasing/decreasing functions, stationary points and optimisation",
          r"$f$ is increasing on $[a, b]$ if $f'(x) \ge 0$ and decreasing if $f'(x) \le 0$ there. Stationary points: "
          r"$f'(x) = 0$. If $f''(a) > 0$ it is a local minimum, if $f''(a) < 0$ a local maximum; if $f''(a) = 0$, check the "
          r"sign of $f'$ either side (a point of inflection keeps the same sign).",
          r"Optimisation: write the quantity in one variable using the constraint, differentiate, set to zero, then "
          r"justify max/min with $f''$. Example: a rectangle with perimeter 40 has area $A = x(20 - x)$, "
          r"$A' = 20 - 2x = 0 \Rightarrow x = 10$, $A'' = -2 < 0$ so maximum area 100. Sketching $y = f'(x)$: stationary "
          r"points of $f$ become roots of $f'$; where $f$ increases, $f'$ is above the axis."),
    _note(_P2, "Ch 8 Integration", "Integration", "Definite integrals, areas and the trapezium rule",
          r"$\int_a^b f'(x)\,dx = [f(x)]_a^b = f(b) - f(a)$. The area between a curve above the $x$-axis and $x = a$, $x = b$ is "
          r"$\int_a^b y\,dx$; below the axis the integral is negative. Area between curves: $\int_a^b (y_{top} - y_{bottom})\,dx$. "
          r"Trapezium rule: $\int_a^b y\,dx \approx \tfrac12 h[y_0 + 2(y_1 + \dots + y_{n-1}) + y_n]$, $h = \tfrac{b - a}{n}$.",
          r"When a region crosses the $x$-axis, find the roots and integrate each part separately, taking the modulus of "
          r"the negative part. Areas involving a line and a curve can also be found by adding or subtracting a triangle "
          r"or trapezium. The trapezium rule over-estimates for a curve that is convex (bending upwards) and "
          r"under-estimates for a concave one; more strips give a better estimate. Pitfall: $n$ strips need $n + 1$ ordinates."),
    # ======================= Pure Mathematics 3 =======================
    _note(_P3, "Ch 1 Algebraic methods", "Algebra", "Arithmetic with algebraic fractions and improper fractions",
          r"Multiply fractions by cancelling common factors and multiplying tops and bottoms; divide by multiplying by the "
          r"reciprocal; add or subtract over a common denominator. An improper algebraic fraction (degree of top $\ge$ "
          r"degree of bottom) is converted by division or by $F(x) \equiv Q(x) \times \text{divisor} + \text{remainder}$.",
          r"Example: $\dfrac{x^2 + 3x + 1}{x + 1}$: write $x^2 + 3x + 1 \equiv (Ax + B)(x + 1) + C$, compare coefficients: "
          r"$A = 1$, $B = 2$, $C = -1$, so it equals $x + 2 - \dfrac{1}{x + 1}$. Always factorise fully before cancelling. "
          r"Pitfall: you can only cancel FACTORS, never single terms in a sum."),
    _note(_P3, "Ch 2 Functions and graphs", "Functions", "Modulus function, its graphs, equations and inequalities",
          r"$|f(x)| = f(x)$ when $f(x) \ge 0$ and $-f(x)$ when $f(x) < 0$. $y = |f(x)|$: reflect the parts below the $x$-axis "
          r"in the $x$-axis. $y = f(|x|)$: take the graph for $x \ge 0$ and reflect it in the $y$-axis.",
          r"Solve $|f(x)| = g(x)$ by sketching, then solving $f(x) = g(x)$ and $-f(x) = g(x)$ and CHECKING each answer in the "
          r"original equation (some are invalid). Example: $|2x - 1| = x + 2$ gives $x = 3$ or $x = -\tfrac13$, both valid. "
          r"For inequalities, the sketch shows where one graph is above the other. Pitfall: the V of $|ax + b|$ touches the "
          r"$x$-axis at $x = -b/a$."),
    _note(_P3, "Ch 2 Functions and graphs", "Functions", "Mappings, composite and inverse functions, combined transformations",
          r"A function maps each input to exactly one output; it is one-to-one or many-to-one. $fg(x) = f(g(x))$: apply $g$ "
          r"first. $f^{-1}$ exists only for one-to-one functions; $ff^{-1}(x) = x$, the graph of $f^{-1}$ is the reflection of "
          r"$f$ in $y = x$, domain of $f^{-1}$ = range of $f$ and range of $f^{-1}$ = domain of $f$. Transformations: "
          r"$f(x + a)$ shifts by $-a$ horizontally, $f(x) + a$ by $+a$ vertically, $f(ax)$ stretches horizontally by $\tfrac1a$, "
          r"$af(x)$ vertically by $a$, $f(-x)$ reflects in the $y$-axis, $-f(x)$ in the $x$-axis.",
          r"Finding an inverse: write $y = f(x)$, make $x$ the subject, swap letters. Example: $f(x) = \dfrac{3x + 1}{x - 2}$ "
          r"gives $f^{-1}(x) = \dfrac{2x + 1}{x - 3}$. For combined transformations of a point, apply inside changes (to $x$) "
          r"and outside changes (to $y$) separately, in the right order. Pitfall: the range of a composite depends on the "
          r"range of the inner function."),
    _note(_P3, "Ch 3 Trigonometric functions", "Trigonometry", "Sec, cosec, cot and the inverse trigonometric functions",
          r"$\sec x = \dfrac{1}{\cos x}$, $\csc x = \dfrac{1}{\sin x}$, $\cot x = \dfrac{1}{\tan x} = \dfrac{\cos x}{\sin x}$. "
          r"Identities: $1 + \tan^2 x \equiv \sec^2 x$ and $1 + \cot^2 x \equiv \csc^2 x$. $\arcsin$: domain $[-1, 1]$, range "
          r"$[-\tfrac\pi2, \tfrac\pi2]$; $\arccos$: domain $[-1, 1]$, range $[0, \pi]$; $\arctan$: domain $\mathbb{R}$, range "
          r"$(-\tfrac\pi2, \tfrac\pi2)$.",
          r"Graphs: $\sec x$ has asymptotes where $\cos x = 0$ and never takes values between $-1$ and $1$; $\cot x$ has period "
          r"$\pi$ and asymptotes where $\tan x = 0$. To solve $\sec x = 2$, rewrite as $\cos x = \tfrac12$. Equations "
          r"mixing $\tan^2$ and $\sec$ become quadratics via $\sec^2 = 1 + \tan^2$. Pitfall: $\sec x \ne \cos^{-1} x$."),
    _note(_P3, "Ch 4 Trigonometric addition formulae", "Trigonometry", "Addition and double-angle formulae and R cos(x - alpha)",
          r"$\sin(A \pm B) \equiv \sin A\cos B \pm \cos A\sin B$; $\cos(A \pm B) \equiv \cos A\cos B \mp \sin A\sin B$; "
          r"$\tan(A \pm B) \equiv \dfrac{\tan A \pm \tan B}{1 \mp \tan A\tan B}$. Double angle: $\sin2A \equiv 2\sin A\cos A$, "
          r"$\cos2A \equiv \cos^2A - \sin^2A \equiv 2\cos^2A - 1 \equiv 1 - 2\sin^2A$, $\tan2A \equiv \dfrac{2\tan A}{1 - \tan^2A}$. "
          r"$a\sin x \pm b\cos x \equiv R\sin(x \pm \alpha)$ and $a\cos x \pm b\sin x \equiv R\cos(x \mp \alpha)$ with "
          r"$R = \sqrt{a^2 + b^2}$, $R\cos\alpha = a$, $R\sin\alpha = b$.",
          r"Example: $3\cos x + 4\sin x = 5\cos(x - 53.1°)$, so its maximum is 5 when $x = 53.1°$, and solving "
          r"$3\cos x + 4\sin x = 2$ becomes $\cos(x - 53.1°) = 0.4$. Exact values like $\sin75°$ come from $\sin(45° + 30°)$. "
          r"Choose the form of $\cos2A$ that leaves ONE trig function. Pitfall: the sign in $\cos(A + B)$ is minus."),
    _note(_P3, "Ch 5 Exponentials and logarithms", "Logarithms and Exponentials", "e^x, ln x, non-linear data and exponential models",
          r"$\dfrac{d}{dx}e^{kx} = ke^{kx}$; $\ln x = \log_e x$ is the inverse of $e^x$, so $e^{\ln x} = x$ and $\ln(e^x) = x$. "
          r"Graph of $y = e^{ax + b} + c$ has asymptote $y = c$. If $y = ax^n$ then $\log y = n\log x + \log a$ (straight line "
          r"of $\log y$ against $\log x$); if $y = ab^x$ then $\log y = x\log b + \log a$ (straight line of $\log y$ against $x$).",
          r"Models $N = N_0e^{kt}$: $N_0$ is the initial value, $k > 0$ growth, $k < 0$ decay; the rate of change "
          r"$\tfrac{dN}{dt} = kN$ is proportional to $N$. Example: $e^{2x} = 7 \Rightarrow x = \tfrac12\ln7$. From a log graph, "
          r"the gradient and intercept give $n$ and $a$ (or $b$ and $a$). Pitfall: $\ln(a + b) \ne \ln a + \ln b$; comment on "
          r"a model's limitations (e.g. unlimited growth)."),
    _note(_P3, "Ch 6 Differentiation", "Differentiation", "Derivatives of trig, exp and ln; chain, product and quotient rules",
          r"$\tfrac{d}{dx}\sin kx = k\cos kx$, $\tfrac{d}{dx}\cos kx = -k\sin kx$, $\tfrac{d}{dx}e^{kx} = ke^{kx}$, "
          r"$\tfrac{d}{dx}\ln x = \tfrac1x$, $\tfrac{d}{dx}\tan kx = k\sec^2kx$, $\tfrac{d}{dx}\sec kx = k\sec kx\tan kx$, "
          r"$\tfrac{d}{dx}\csc kx = -k\csc kx\cot kx$, $\tfrac{d}{dx}\cot kx = -k\csc^2kx$. Chain rule "
          r"$\tfrac{dy}{dx} = \tfrac{dy}{du}\tfrac{du}{dx}$; product rule $(uv)' = uv' + vu'$; quotient rule "
          r"$\left(\tfrac uv\right)' = \tfrac{vu' - uv'}{v^2}$; $\tfrac{dy}{dx} = 1 \big/ \tfrac{dx}{dy}$.",
          r"Inverse trig: $\tfrac{d}{dx}\arcsin x = \tfrac{1}{\sqrt{1 - x^2}}$, $\tfrac{d}{dx}\arccos x = -\tfrac{1}{\sqrt{1 - x^2}}$, "
          r"$\tfrac{d}{dx}\arctan x = \tfrac{1}{1 + x^2}$. Example: $y = x^2e^{3x}$ gives $y' = e^{3x}(2x + 3x^2)$. Trig "
          r"derivatives need RADIANS. Pitfall: in the quotient rule the top is $vu' - uv'$ (order matters)."),
    _note(_P3, "Ch 7 Integration", "Integration", "Standard integrals, f(ax + b), trig identities and the reverse chain rule",
          r"$\int e^x dx = e^x + c$, $\int \tfrac1x dx = \ln|x| + c$, $\int\cos x\,dx = \sin x + c$, $\int\sin x\,dx = -\cos x + c$, "
          r"$\int\sec^2x\,dx = \tan x + c$, $\int\csc x\cot x\,dx = -\csc x + c$, $\int\csc^2x\,dx = -\cot x + c$, "
          r"$\int\sec x\tan x\,dx = \sec x + c$. $\int f'(ax + b)\,dx = \tfrac1a f(ax + b) + c$. "
          r"$\int \tfrac{kf'(x)}{f(x)}dx = k\ln|f(x)| + c$; $\int kf'(x)(f(x))^n dx$: try $(f(x))^{n+1}$ and adjust.",
          r"Use identities to make an integrable form: $\sin^2x = \tfrac12(1 - \cos2x)$, $\cos^2x = \tfrac12(1 + \cos2x)$, "
          r"$\tan^2x = \sec^2x - 1$. Example: $\int\tfrac{2x}{x^2 + 5}dx = \ln(x^2 + 5) + c$. Always differentiate your answer to "
          r"check, then adjust the constant factor. Pitfall: $\int\tfrac{1}{3x + 1}dx = \tfrac13\ln|3x + 1| + c$."),
    _note(_P3, "Ch 8 Numerical methods", "Algebra", "Locating roots and fixed point iteration",
          r"If $f$ is continuous on $[a, b]$ and $f(a)$, $f(b)$ have opposite signs, there is a root between $a$ and $b$. To "
          r"iterate, rearrange $f(x) = 0$ into $x = g(x)$ and use $x_{n+1} = g(x_n)$.",
          r"Show a root is correct to 3 d.p. by checking the sign change of $f$ on the interval between the bounds, e.g. "
          r"$f(1.3245)$ and $f(1.3255)$. Iterations converge in a staircase (when $0 < g'(x) < 1$ near the root) or a "
          r"cobweb ($-1 < g'(x) < 0$) and diverge if $|g'(x)| > 1$. Sign-change checks fail for repeated roots or "
          r"asymptotes. Pitfall: different rearrangements of the same equation can converge to different roots or not at all."),
    # ======================= Pure Mathematics 4 =======================
    _note(_P4, "Ch 1 Proof", "Proof", "Proof by contradiction",
          r"Assume the statement is NOT true, use logical steps to reach something impossible (a contradiction of the "
          r"assumption or of a known fact), and conclude the original statement is true. Rational numbers can be written as "
          r"$\tfrac ab$ with integers $a, b$; irrational numbers cannot.",
          r"Classic: $\sqrt2$ is irrational. Assume $\sqrt2 = \tfrac ab$ in lowest terms; then $a^2 = 2b^2$, so $a$ is even, "
          r"$a = 2k$, giving $b^2 = 2k^2$, so $b$ is even too: a contradiction of lowest terms. Also: infinitely many primes "
          r"(assume a finite list and multiply them, add 1). Pitfall: the negation of 'all multiples of 5 are odd' is 'at "
          r"least one multiple of 5 is even', not 'all are even'."),
    _note(_P4, "Ch 2 Partial fractions", "Algebra", "Partial fractions: distinct, repeated and improper",
          r"$\dfrac{px + q}{(x - a)(x - b)} \equiv \dfrac{A}{x - a} + \dfrac{B}{x - b}$; three distinct linear factors give three "
          r"terms. A repeated factor needs $\dfrac{A}{x - a} + \dfrac{B}{(x - b)} + \dfrac{C}{(x - b)^2}$. An improper fraction "
          r"(top degree $\ge$ bottom degree) must first be divided.",
          r"Find constants by substituting the roots of the linear factors (cover-up), then compare coefficients for any "
          r"constant left over. Example: $\dfrac{5x + 1}{(x + 1)(x - 1)} = \dfrac{2}{x + 1} + \dfrac{3}{x - 1}$ "
          r"(put $x = -1$: $-4 = -2A$; $x = 1$: $6 = 2B$). Pitfall: forgetting the $(x - b)$ term when $(x - b)^2$ appears."),
    _note(_P4, "Ch 3 Coordinate geometry in the (x, y) plane", "Coordinate Geometry", "Parametric equations and curve sketching",
          r"A curve can be given by $x = p(t)$, $y = q(t)$; each $t$ gives a point. Convert to Cartesian form by eliminating "
          r"$t$ (substitution, or a trig identity such as $\sin^2t + \cos^2t = 1$). For $y = f(x)$ obtained this way, the domain "
          r"of $f$ is the range of $p(t)$ and the range of $f$ is the range of $q(t)$.",
          r"Example: $x = 3\cos t$, $y = 3\sin t$ gives the circle $x^2 + y^2 = 9$; $x = t^2$, $y = 2t$ gives $y^2 = 4x$. To "
          r"sketch, tabulate a few values of $t$ and plot $(x, y)$, noting the restricted $t$-interval. Intersections with "
          r"a line: substitute $x(t)$ and $y(t)$ into the line and solve for $t$. Pitfall: a restricted $t$ gives only part "
          r"of the Cartesian curve."),
    _note(_P4, "Ch 4 Binomial expansion", "Algebra", "Binomial expansion for negative and fractional powers",
          r"$(1 + x)^n = 1 + nx + \dfrac{n(n - 1)}{2!}x^2 + \dfrac{n(n - 1)(n - 2)}{3!}x^3 + \dots$, an infinite series for "
          r"$n \notin \mathbb{N}$, valid for $|x| < 1$. $(1 + bx)^n$ is valid for $|x| < \tfrac{1}{|b|}$ and $(a + bx)^n$ for "
          r"$|x| < \left|\tfrac ab\right|$.",
          r"For $(a + bx)^n$, take out $a^n$ first: $(4 + x)^{1/2} = 2(1 + \tfrac x4)^{1/2}$. Example: "
          r"$(1 - 2x)^{-1} = 1 + 2x + 4x^2 + 8x^3 + \dots$ for $|x| < \tfrac12$. Split a fraction like "
          r"$\dfrac{f(x)}{(1 + x)(2 - x)}$ into partial fractions, then expand each part and add. Use the expansion to "
          r"approximate a value by choosing $x$ inside the validity range."),
    _note(_P4, "Ch 5 Differentiation", "Differentiation", "Parametric and implicit differentiation, rates of change",
          r"Parametric: $\dfrac{dy}{dx} = \dfrac{dy/dt}{dx/dt}$. Implicit: differentiate every term with respect to $x$, using "
          r"$\dfrac{d}{dx}f(y) = f'(y)\dfrac{dy}{dx}$, so $\dfrac{d}{dx}y^n = ny^{n-1}\dfrac{dy}{dx}$ and "
          r"$\dfrac{d}{dx}(xy) = x\dfrac{dy}{dx} + y$. Connected rates: $\dfrac{dV}{dt} = \dfrac{dV}{dr} \times \dfrac{dr}{dt}$.",
          r"Implicit example: $x^2 + y^2 = 25$ gives $2x + 2y\tfrac{dy}{dx} = 0$, so $\tfrac{dy}{dx} = -\tfrac xy$. Stationary "
          r"points: set the numerator to 0 and solve with the curve's equation. A vertical tangent occurs where "
          r"$dx/dt = 0$. Rates: a sphere's volume grows at $10\,\text{cm}^3\,\text{s}^{-1}$; with $\tfrac{dV}{dr} = 4\pi r^2$, "
          r"$\tfrac{dr}{dt} = \tfrac{10}{4\pi r^2}$. Pitfall: forgetting the $\tfrac{dy}{dx}$ on $y$ terms."),
    _note(_P4, "Ch 6 Integration", "Integration", "Substitution, parts, partial fractions, volumes and parametric areas",
          r"Integration by parts: $\int u\dfrac{dv}{dx}dx = uv - \int v\dfrac{du}{dx}dx$. Substitution: change the variable, "
          r"replace $dx$, and change the limits. Volume of revolution about the $x$-axis: $V = \pi\int_a^b y^2\,dx$. Parametric "
          r"area: $\int y\,dx = \int y(t)\,x'(t)\,dt$ with $t$-limits.",
          r"Parts: let $u$ be the factor that simplifies when differentiated ($x$, or $\ln x$); e.g. "
          r"$\int xe^x dx = xe^x - e^x + c$. Partial fractions turn rational functions into logs: "
          r"$\int\tfrac{1}{x(x + 1)}dx = \ln\left|\tfrac{x}{x + 1}\right| + c$. Volumes made from two curves subtract the inner "
          r"volume. Pitfall: with substitution, either change the limits or change back to $x$, not neither."),
    _note(_P4, "Ch 6 Integration", "Differential Equations", "First order separable differential equations and modelling",
          r"If $\dfrac{dy}{dx} = f(x)g(y)$, then $\int\dfrac{1}{g(y)}dy = \int f(x)\,dx$. Add ONE constant, then use a "
          r"boundary condition to find a particular solution.",
          r"Modelling: 'the rate of change of $P$ is proportional to $P$' gives $\tfrac{dP}{dt} = kP$, so "
          r"$P = Ae^{kt}$. Example: $\tfrac{dy}{dx} = xy$, $y = 2$ at $x = 0$: $\ln y = \tfrac12x^2 + c \Rightarrow y = 2e^{x^2/2}$. "
          r"Interpret constants in context and comment on the model's long-term behaviour. Pitfall: when a log appears on "
          r"both sides, combine logs before exponentiating."),
    _note(_P4, "Ch 7 Vectors", "Vectors", "Vectors in 2D and 3D: magnitude, position vectors and geometry",
          r"A vector has magnitude and direction; in 3D, $\mathbf a = a_1\mathbf i + a_2\mathbf j + a_3\mathbf k$ and "
          r"$|\mathbf a| = \sqrt{a_1^2 + a_2^2 + a_3^2}$. $\overrightarrow{AB} = \mathbf b - \mathbf a$. Distance between points "
          r"$= |\overrightarrow{AB}|$. Unit vector $\hat{\mathbf a} = \mathbf a/|\mathbf a|$. Parallel vectors are scalar multiples.",
          r"Geometric proofs: express routes through a figure in terms of two base vectors and compare coefficients "
          r"(two non-parallel vectors give unique coefficients). The angle a vector makes with the $x$-axis: "
          r"$\cos\theta_x = \tfrac{a_1}{|\mathbf a|}$. Example: $\mathbf a = 2\mathbf i - \mathbf j + 2\mathbf k$ has "
          r"$|\mathbf a| = 3$."),
    _note(_P4, "Ch 7 Vectors", "Vectors", "Vector equation of a line, intersections and the scalar product",
          r"A line through $A$ parallel to $\mathbf b$: $\mathbf r = \mathbf a + \lambda\mathbf b$; through $C$ and $D$: "
          r"$\mathbf r = \mathbf c + \lambda(\mathbf d - \mathbf c)$. $\mathbf a \cdot \mathbf b = |\mathbf a||\mathbf b|\cos\theta "
          r"= a_1b_1 + a_2b_2 + a_3b_3$; non-zero vectors are perpendicular iff $\mathbf a \cdot \mathbf b = 0$. Lines are skew if "
          r"they are not parallel and do not intersect.",
          r"Intersection: set the two line equations equal, solve two component equations for $\lambda$ and $\mu$, check the "
          r"third; if it fails, the lines are skew. Acute angle between lines: $\cos\theta = \left|\tfrac{\mathbf a \cdot \mathbf b}"
          r"{|\mathbf a||\mathbf b|}\right|$ using DIRECTION vectors. Foot of perpendicular from $P$: find $\lambda$ with "
          r"$\overrightarrow{PX} \cdot \mathbf b = 0$. Pitfall: using position vectors instead of direction vectors in the angle."),
    # ======================= Mechanics 1 =======================
    _note(_M1, "Ch 1 Mathematical models in mechanics", "Mechanics", "Modelling assumptions and SI units",
          r"Models simplify real situations. Standard assumptions: particle (size ignored, mass at a point), rod (rigid, "
          r"one-dimensional), lamina (two-dimensional), light (mass ignored), inextensible (length fixed), smooth "
          r"(no friction), uniform (mass evenly spread), air resistance ignored. SI units: kg, m, s; derived m s$^{-1}$, "
          r"m s$^{-2}$, N $=$ kg m s$^{-2}$.",
          r"For each assumption know what it lets you ignore: 'light inextensible string' means equal tension throughout "
          r"and equal accelerations of connected bodies; 'smooth pulley' means equal tension on both sides. Convert to SI "
          r"first: $72\,\text{km h}^{-1} = 20\,\text{m s}^{-1}$. Weight $= mg$ with $g = 9.8\,\text{m s}^{-2}$."),
    _note(_M1, "Ch 2 Constant acceleration", "Mechanics", "Motion graphs, suvat formulae and vertical motion under gravity",
          r"Gradient of a displacement–time graph is velocity; gradient of a velocity–time graph is acceleration; area under "
          r"a velocity–time graph is displacement (distance if velocity stays positive); area under an acceleration–time "
          r"graph is change in velocity. Constant acceleration: $v = u + at$, $s = \left(\tfrac{u + v}{2}\right)t$, "
          r"$v^2 = u^2 + 2as$, $s = ut + \tfrac12at^2$, $s = vt - \tfrac12at^2$.",
          r"List $s, u, v, a, t$, mark the unknown and the one not needed, and pick the formula without that letter. Vertical "
          r"motion: $a = -9.8$ taking up as positive; at the top $v = 0$. Example: a ball thrown up at 14.7 m s$^{-1}$ reaches "
          r"$s = \tfrac{14.7^2}{2 \times 9.8} = 11.0$ m. Average speed = total distance / time; average velocity = "
          r"displacement / time. Pitfall: mixing signs when the object changes direction."),
    _note(_M1, "Ch 3 Vectors in mechanics", "Mechanics", "Vectors in mechanics: i, j components, velocity and position",
          r"Write vectors as $a\mathbf i + b\mathbf j$; add and subtract componentwise; magnitude $\sqrt{a^2 + b^2}$; direction "
          r"via $\tan\theta = \tfrac ba$. Speed is the magnitude of velocity. Constant velocity: $\mathbf r = \mathbf r_0 + \mathbf vt$; "
          r"constant acceleration: $\mathbf v = \mathbf u + \mathbf at$. A particle in equilibrium has zero resultant force.",
          r"Example: $\mathbf v = (3\mathbf i - 4\mathbf j)$ m s$^{-1}$ has speed 5 m s$^{-1}$ on a bearing found from the "
          r"angle with $\mathbf j$ (north). 'When is P due north of Q?': set the $\mathbf i$ components of their position "
          r"vectors equal. 'Parallel to $\mathbf i + 2\mathbf j$': the components are in ratio 1 : 2. Pitfall: bearings are "
          r"measured clockwise from north ($\mathbf j$)."),
    _note(_M1, "Ch 4 Dynamics of a particle moving in a straight line", "Mechanics", "Newton's laws, F = ma, connected particles and pulleys",
          r"Newton's first law: no resultant force means no change of velocity. Second law: $F = ma$ (resultant force in the "
          r"direction of acceleration), also as vectors $\mathbf F = m\mathbf a$. Third law: equal and opposite reactions. "
          r"Connected particles can be treated separately or, if moving along one line, as a single particle.",
          r"Draw a force diagram for EACH body, then write $F = ma$ in the direction of motion. Two masses over a smooth pulley "
          r"($m_1 > m_2$): $m_1g - T = m_1a$ and $T - m_2g = m_2a$, so $a = \tfrac{(m_1 - m_2)g}{m_1 + m_2}$. A car towing a "
          r"trailer: the tow bar tension is internal when treating them together. Force on a pulley = vector sum of the "
          r"two tensions. Pitfall: weight is $mg$ newtons, not $m$."),
    _note(_M1, "Ch 5 Forces and friction", "Mechanics", "Resolving forces, inclined planes and friction",
          r"The component of a force $F$ in a direction at angle $\theta$ to it is $F\cos\theta$ (perpendicular: $F\sin\theta$). "
          r"On an inclined plane resolve parallel and perpendicular to the plane: weight components $mg\sin\alpha$ down the "
          r"slope and $mg\cos\alpha$ into it. Friction $F \le \mu R$; the limiting (maximum) value is $\mu R$, acting against "
          r"the motion (or tendency to move).",
          r"Example: a 2 kg block slides down a rough slope at $30°$ with $\mu = 0.2$: $R = 2g\cos30° = 16.97$ N, friction "
          r"$= 3.39$ N, so $2a = 2g\sin30° - 3.39$ and $a = 3.2\,\text{m s}^{-2}$. If a pulling force acts at an angle, it "
          r"changes $R$ and therefore the friction. Pitfall: $R$ is not always $mg$."),
    _note(_M1, "Ch 6 Momentum and impulse", "Mechanics", "Momentum, impulse and conservation of momentum",
          r"Momentum $= mv$ (N s). Impulse of a constant force $= Ft$ = change of momentum: $I = mv - mu$. Conservation of "
          r"momentum: $m_1u_1 + m_2u_2 = m_1v_1 + m_2v_2$ for a collision with no external impulse.",
          r"Choose a positive direction and give velocities signs. Example: 2 kg at 5 m s$^{-1}$ hits 3 kg at rest and they "
          r"coalesce: $10 = 5v$, $v = 2$ m s$^{-1}$. The impulse on each body in a collision is equal and opposite. "
          r"Impulse on a ball bouncing off a wall: $m(v - (-u)) = m(u + v)$. Pitfall: forgetting a velocity reverses sign."),
    _note(_M1, "Ch 7 Statics of a particle", "Mechanics", "Equilibrium of a particle and limiting friction",
          r"In static equilibrium the resultant force is zero: resolve in two perpendicular directions and set each sum to "
          r"zero (or use a triangle of forces / Lami-style geometry). Limiting equilibrium: on the point of moving, "
          r"$F = \mu R$; otherwise $F < \mu R$ and friction opposes the direction the body would move.",
          r"Example: a 5 kg particle held on a rough slope at $25°$ ($\mu = 0.3$) by a force $P$ up the slope, on the point of "
          r"slipping DOWN: friction acts up the slope: $P + 0.3 \times 5g\cos25° = 5g\sin25°$, so $P = 7.4$ N. On the point of "
          r"moving UP, friction reverses. Pitfall: decide the direction of possible motion before placing friction."),
    _note(_M1, "Ch 8 Moments", "Mechanics", "Moments, equilibrium of rods, centres of mass and tilting",
          r"Moment of $F$ about $P$ = $|F| \times d$, where $d$ is the perpendicular distance from $P$ to the line of action "
          r"($F d\sin\theta$ when $d$ is measured along a rod at angle $\theta$). A rigid body in equilibrium has zero resultant "
          r"force AND zero resultant moment about any point. On the point of tilting about a support, the reaction at every "
          r"other support is zero.",
          r"Take moments about the point where an unknown force acts to eliminate it. Example: a uniform 4 m rod of weight "
          r"60 N on supports at its ends with a 40 N load 1 m from A: moments about A give $4R_B = 60 \times 2 + 40 \times 1$, "
          r"$R_B = 40$ N, $R_A = 60$ N. A non-uniform rod's weight acts at its centre of mass, found from the moment equation. "
          r"Pitfall: moments must all be about the SAME point."),
    # ======================= Mechanics 2 =======================
    _note(_M2, "Ch 1 Projectiles", "Mechanics", "Projectile motion: components, time of flight, range and trajectory",
          r"Treat horizontal and vertical motion separately: horizontally constant velocity $U\cos\alpha$; vertically "
          r"$u = U\sin\alpha$ and $a = -g$. For projection from a horizontal plane: time of flight $\dfrac{2U\sin\alpha}{g}$, "
          r"time to greatest height $\dfrac{U\sin\alpha}{g}$, range $\dfrac{U^2\sin2\alpha}{g}$ (maximum at $\alpha = 45°$), "
          r"trajectory $y = x\tan\alpha - \dfrac{gx^2(1 + \tan^2\alpha)}{2U^2}$.",
          r"Time links the two directions: find $t$ from one component, use it in the other. At the highest point the vertical "
          r"velocity is 0. Speed at any time: $\sqrt{v_x^2 + v_y^2}$, direction $\tan^{-1}(v_y/v_x)$. Example: a ball kicked at "
          r"20 m s$^{-1}$ at $30°$ lands after $\tfrac{2 \times 10}{9.8} = 2.04$ s, $35.3$ m away. Pitfall: the formulae only "
          r"apply when landing at the launch height; otherwise use suvat with the actual $s$."),
    _note(_M2, "Ch 2 Variable acceleration", "Mechanics", "Variable acceleration with calculus, including vectors",
          r"$v = \dfrac{ds}{dt}$, $a = \dfrac{dv}{dt} = \dfrac{d^2s}{dt^2}$; going back, $s = \int v\,dt$, $v = \int a\,dt$ (use initial "
          r"conditions for the constants). In vector form $\mathbf v = \dot{\mathbf r} = \dot x\mathbf i + \dot y\mathbf j$, "
          r"$\mathbf a = \dot{\mathbf v} = \ddot{\mathbf r}$, and $\mathbf v = \int\mathbf a\,dt$, $\mathbf r = \int\mathbf v\,dt$.",
          r"Example: $v = 6t - t^2$: at rest when $t = 0$ or 6; $a = 6 - 2t$. Distance travelled when the particle reverses: "
          r"split the integral at the time $v = 0$ and add magnitudes. Constant acceleration in vectors: $\mathbf v = \mathbf u + "
          r"\mathbf at$, $\mathbf r = \mathbf ut + \tfrac12\mathbf at^2$. Pitfall: suvat does NOT apply when $a$ depends on $t$."),
    _note(_M2, "Ch 3 Centres of mass", "Mechanics", "Centres of mass of particles, laminas and frameworks; equilibrium and tipping",
          r"$\sum m_ix_i = \bar x\sum m_i$ (and similarly for $y$); in vectors $\sum m_i\mathbf r_i = \bar{\mathbf r}\sum m_i$. A uniform "
          r"lamina's centre of mass lies on every axis of symmetry; a triangle's is at the centroid "
          r"$\left(\tfrac{x_1 + x_2 + x_3}{3}, \tfrac{y_1 + y_2 + y_3}{3}\right)$, two-thirds along each median from the vertex. "
          r"Composite shapes: treat each piece as a particle at its own centre of mass (holes have negative mass).",
          r"Freely suspended from a point, a lamina hangs with its centre of mass vertically below that point: the angle with the "
          r"vertical is found from $\tan\theta = \tfrac{\text{horizontal offset}}{\text{vertical distance}}$. On a rough slope "
          r"it is about to tip when the centre of mass is directly above the lowest contact vertex. Frameworks: each rod is a "
          r"particle at its midpoint with mass proportional to length. Pitfall: choose and state axes before calculating."),
    _note(_M2, "Ch 4 Work and energy", "Mechanics", "Work, kinetic and potential energy, work–energy principle and power",
          r"Work done = force component in the direction of motion $\times$ distance; against gravity $mgh$. KE $= \tfrac12mv^2$, "
          r"PE $= mgh$ (choose a zero level). Conservation of mechanical energy when only gravity does work; otherwise the "
          r"work–energy principle: change in total energy = work done by the other forces (e.g. initial energy − work done "
          r"against friction = final energy). Power = rate of doing work; for a vehicle $P = Fv$.",
          r"Example: a 1200 kg car with engine power 30 kW at 15 m s$^{-1}$ has driving force $F = 2000$ N; with resistance "
          r"800 N its acceleration is $\tfrac{1200}{1200} = 1\,\text{m s}^{-2}$. On a slope, include the weight component in "
          r"$F = ma$. Maximum speed: driving force = resistances. Pitfall: work against friction uses the friction force "
          r"times distance along the path, not vertical height."),
    _note(_M2, "Ch 5 Impulses and collisions", "Mechanics", "Impulse and momentum as vectors, restitution and kinetic energy loss",
          r"$\mathbf I = m\mathbf v - m\mathbf u$ and $m_1\mathbf u_1 + m_2\mathbf u_2 = m_1\mathbf v_1 + m_2\mathbf v_2$. "
          r"Newton's law of restitution: $e = \dfrac{\text{speed of separation}}{\text{speed of approach}}$, $0 \le e \le 1$ "
          r"($e = 1$ perfectly elastic, $e = 0$ they coalesce). For a smooth plane: speed of rebound $= e \times$ speed of "
          r"approach. KE lost $= \left(\tfrac12m_1u_1^2 + \tfrac12m_2u_2^2\right) - \left(\tfrac12m_1v_1^2 + \tfrac12m_2v_2^2\right)$.",
          r"Two unknowns need two equations: conservation of momentum and restitution, e.g. "
          r"$v_2 - v_1 = e(u_1 - u_2)$ with a consistent positive direction. Successive impacts: work through each collision "
          r"in turn, then check whether a further collision happens (compare velocities). Pitfall: the restitution equation "
          r"uses relative velocities with signs, not just speeds."),
    _note(_M2, "Ch 6 Statics of rigid bodies", "Mechanics", "Rigid bodies in equilibrium: rods, ladders and hinges",
          r"For a rigid body in static equilibrium the resultant force in every direction is zero and the resultant moment "
          r"about any point is zero. Friction $F \le \mu R$, with $F = \mu R$ in limiting equilibrium, opposing the "
          r"direction of impending motion.",
          r"Ladder against a smooth wall on rough ground: resolve horizontally ($F = S$, the wall reaction), vertically "
          r"($R = $ total weight), and take moments about the foot. Example: a uniform 4 m ladder of weight $W$ at $60°$ to the "
          r"ground: $S \times 4\sin60° = W \times 2\cos60°$, so $S = 0.289W$ and the least $\mu$ is 0.289. A hinge gives a "
          r"reaction with two unknown components. Pitfall: 'smooth' means the reaction is perpendicular to that surface."),
    # ======================= Mechanics 3 =======================
    _note(_M3, "Ch 1 Kinematics", "Mechanics", "Acceleration varying with time and with displacement",
          r"$v = \dfrac{dx}{dt}$, $a = \dfrac{dv}{dt} = \dfrac{d^2x}{dt^2}$; $v = \int a\,dt$, $x = \int v\,dt$. When acceleration "
          r"depends on displacement use $a = v\dfrac{dv}{dx} = \dfrac{d}{dx}\left(\tfrac12v^2\right)$, then separate variables.",
          r"Example: $a = -4x$ with $v = 6$ at $x = 0$: $\tfrac12v^2 = -2x^2 + 18$, so $v^2 = 36 - 4x^2$ and the particle "
          r"turns at $x = 3$. When $a$ is given as a function of $v$, use $a = \tfrac{dv}{dt}$ for time or $v\tfrac{dv}{dx}$ for "
          r"distance. Pitfall: always use the boundary condition to find the constant immediately."),
    _note(_M3, "Ch 2 Elastic strings and springs", "Mechanics", "Hooke's law and elastic potential energy",
          r"Hooke's law: $T = \dfrac{\lambda x}{l}$, where $\lambda$ is the modulus of elasticity, $l$ the natural length and $x$ "
          r"the extension (a spring can also be compressed). Work done stretching from natural length to extension $x$, and "
          r"the elastic potential energy stored, is $\dfrac{\lambda x^2}{2l}$. With no other external forces, "
          r"KE + gravitational PE + elastic PE is constant.",
          r"Equilibrium: tension equals the weight component, e.g. a mass $m$ hanging on a string: $mg = \tfrac{\lambda e}{l}$. "
          r"Energy problems: write initial and final totals including EPE, e.g. a particle released from a stretched string "
          r"on a rough surface: initial EPE − work against friction = KE at the moment the string goes slack. An elastic "
          r"STRING goes slack (no tension) below its natural length; a spring pushes back. Pitfall: $x$ is the extension, "
          r"not the stretched length."),
    _note(_M3, "Ch 3 Dynamics", "Mechanics", "Variable forces, gravitation and simple harmonic motion",
          r"Variable force: $F = ma$ with $a = v\tfrac{dv}{dx}$ or $\tfrac{dv}{dt}$. Newton's law of gravitation: "
          r"$F = \dfrac{Gm_1m_2}{d^2}$ (and $\tfrac{k}{x^2}$ form, with $k$ found from $g$ at the Earth's surface). SHM: "
          r"$\ddot x = -\omega^2x$, $v^2 = \omega^2(a^2 - x^2)$, period $T = \dfrac{2\pi}{\omega}$, max speed $a\omega$, max "
          r"acceleration $a\omega^2$; $x = a\sin\omega t$ from the centre, $x = a\cos\omega t$ from an end.",
          r"A particle on a spring or a taut string moves with SHM about its EQUILIBRIUM position: show $\ddot x = -\omega^2x$ by "
          r"writing $F = ma$ at a general displacement $x$ from equilibrium. On a string, SHM holds only while it is taut; "
          r"if the amplitude exceeds the equilibrium extension, the particle moves freely under gravity for part of the "
          r"motion. Example: $\omega = 2$, $a = 0.5$ m gives $T = \pi$ s and max speed 1 m s$^{-1}$."),
    _note(_M3, "Ch 4 Circular motion", "Mechanics", "Horizontal and vertical circular motion",
          r"$v = r\omega$. Acceleration towards the centre $r\omega^2 = \dfrac{v^2}{r}$, so the resultant inward force is "
          r"$mr\omega^2 = \dfrac{mv^2}{r}$. Vertical circle: radial acceleration $\tfrac{v^2}{r}$, tangential $r\ddot\theta$; use "
          r"conservation of energy to link speeds. A particle on a rod or a bead on a wire completes circles if its speed at the "
          r"top is $> 0$; on a string, if the tension at the top is $\ge 0$ (needs $v^2 \ge gr$ there).",
          r"Conical pendulum: resolve vertically ($T\cos\theta = mg$) and horizontally ($T\sin\theta = mr\omega^2$). Banked track "
          r"with no friction: $\tan\theta = \tfrac{v^2}{rg}$. When contact force or tension becomes zero, the particle leaves "
          r"the circle and moves as a projectile. Pitfall: the radius of a conical pendulum is $l\sin\theta$, not $l$."),
    _note(_M3, "Ch 5 Further centres of mass", "Mechanics", "Centres of mass by calculus: laminas and solids of revolution",
          r"Lamina under $y = f(x)$: $\bar x = \dfrac{\int xy\,dx}{\int y\,dx}$, $\bar y = \dfrac{\tfrac12\int y^2dx}{\int y\,dx}$. "
          r"Uniform solid of revolution about the $x$-axis: $\bar x = \dfrac{\int\pi y^2x\,dx}{\int\pi y^2dx}$ (about the "
          r"$y$-axis use $x^2$ and $dy$). Standard results: solid hemisphere $\tfrac38R$ from the centre, hemispherical shell "
          r"$\tfrac12R$, solid cone $\tfrac34h$ from the vertex ($\tfrac14h$ from the base), conical shell $\tfrac23h$ from the "
          r"vertex.",
          r"Composite solids: combine standard results with the particle formula $\sum m_i\bar x_i = \bar x\sum m_i$ (masses "
          r"proportional to volumes for uniform bodies). A non-uniform body: include the density function inside the "
          r"integrals. Suspended or resting bodies are then handled as in M2. Pitfall: measure every $\bar x$ from the SAME "
          r"origin."),
    _note(_M3, "Ch 6 Statics of rigid bodies", "Mechanics", "Equilibrium, toppling and sliding",
          r"A body resting on a rough inclined plane is in equilibrium only if the line of action of its weight passes "
          r"through the face in contact with the plane. It is on the point of sliding when $F = \mu R$ and on the point of "
          r"toppling when the reaction acts at the edge about which it would turn.",
          r"Decide which happens first: find the angle (or force) at which sliding starts ($\tan\alpha = \mu$ on a slope) and "
          r"the angle at which toppling starts (centre of mass above the lower edge: $\tan\alpha = \tfrac{\text{half-width}}"
          r"{\text{height of centre of mass}}$); the smaller angle wins. A pushing force applied high up makes toppling more "
          r"likely: take moments about the edge. Pitfall: when toppling, the normal reaction is NOT at the centre."),
]
