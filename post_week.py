"""Post a week's materials to the Econ 204 site and rebuild the schedule and assignments pages.

Usage (from the econ204_book folder):
    python post_week.py 3            # copy week 3 slides, notebook and problem set, then rebuild the pages
    python post_week.py              # just rebuild schedule.md and assignments.md from what is posted
    python post_week.py --syllabus   # also copy the latest syllabus PDF
    python post_week.py 3 --src /path/to/econ204b

Only the files named in WEEKS are ever copied, so solutions and exams in the
private econ204b repo can't end up on the site by accident.
"""

import argparse
import shutil
from pathlib import Path

BOOK = Path(__file__).resolve().parent
DEFAULT_SRC = Path("~/code/teaching/econ204b").expanduser()
REPO = "p-rupert/econ204_book"

WEEKS = [
    dict(n=1, dates="Jan 5, 7", topic="Why dynamic programming",
         desc="The template, cake eating, sequence vs. recursive problems, contraction mappings.",
         readings=["LS chapter 3; SLP chapters 3 and 4",
                   "Stachurski, *Economic Dynamics*, pp. 1–14; Krueger notes, pp. 1–24"],
         slides="week01_why_dp.pdf", nb="week01_cake_eating.ipynb", ps="ps01.pdf", due="Sun, Jan 10"),
    dict(n=2, dates="Jan 12, 14", topic="From theory to the computer",
         desc="Grids and arrays, one Bellman step by hand and in code, linear vs. cubic interpolation.",
         readings=["LS chapter 4",
                   "Judd (1998), chapters 6 (approximation) and 12 (numerical dynamic programming)"],
         slides="week02_theory_to_computer.pdf", nb="week02_theory_to_computer.ipynb", ps="ps02.pdf", due="Sun, Jan 17"),
    dict(n=3, dates="Jan 19, 21", topic="Finite horizons and uncertainty",
         desc="Inventories, Markov chains, stochastic growth.",
         readings=["LS chapter 2; SLP chapters 8 and 9",
                   "Scarf (1960), The optimality of (S, s) policies in the dynamic inventory problem"],
         slides="week03_finite_horizon_markov.pdf", nb="week03_markov.ipynb", ps="ps03.pdf", due="Sun, Jan 24"),
    dict(n=4, dates="Jan 26, 28", topic="Computation I",
         desc="Value function iteration at realistic β, two kinds of error, Howard's improvement.",
         readings=["Howard (1960), *Dynamic Programming and Markov Processes*",
                   "Aruoba, Fernández-Villaverde and Rubio-Ramírez (2006), Comparing solution methods for dynamic equilibrium economies, *JEDC*"],
         slides="week04_computation.pdf", nb="week04_computation.ipynb", ps="ps04.pdf", due="Sun, Jan 31"),
    dict(n=5, dates="Feb 2, 4", topic="Review and midterm",
         desc="Review on Tuesday. **Midterm** in class on Thursday, February 4: closed book, calculator allowed, covers weeks 1–4.",
         readings=[], slides="week05_review.pdf", nb=None, ps=None, due=None),
    dict(n=6, dates="Feb 9, 11", topic="Computation II",
         desc="Discretizing shocks, the endogenous grid method, Euler-equation errors.",
         readings=["Tauchen (1986), Finite state Markov-chain approximations to univariate and vector autoregressions, *Economics Letters*",
                   "Rouwenhorst (1995), Asset pricing implications of equilibrium business cycle models, in Cooley (1995)",
                   "Kopecky and Suen (2010), Finite state Markov-chain approximations to highly persistent processes, *RED*",
                   "Carroll (2006), The method of endogenous gridpoints for solving dynamic stochastic optimization problems, *Economics Letters*",
                   "Santos (2000), Accuracy of numerical solutions using the Euler equation residuals, *Econometrica*"],
         slides="week06_stochastic_growth.pdf", nb="week06_stochastic_growth.ipynb", ps="ps06.pdf", due="Sun, Feb 14"),
    dict(n=7, dates="Feb 16, 18", topic="Business cycles with a labor choice",
         desc="Indivisible labor, the HP filter, shooting vs. dynamic programming.",
         readings=["Kydland and Prescott (1982), Time to build and aggregate fluctuations, *Econometrica*",
                   "Hansen (1985), Indivisible labor and the business cycle, *JME*",
                   "Rogerson (1988), Indivisible labor, lotteries and equilibrium, *JME*",
                   "Cooley (1995), chapter 1",
                   "Gomme and Rupert (2007), Theory, measurement and calibration of macroeconomic models, *JME*",
                   "Hodrick and Prescott (1997), Postwar U.S. business cycles, *JMCB*",
                   "Hamilton (2018), Why you should never use the Hodrick-Prescott filter, *REStat*"],
         slides="week07_rbc_labor.pdf", nb="week07_rbc_labor.ipynb", ps="ps07.pdf", due="Sun, Feb 21"),
    dict(n=8, dates="Feb 23, 25", topic="Discrete choice",
         desc="Rust's bus engines and estimation, marriage and divorce.",
         readings=["Rust (1987), Optimal replacement of GMC bus engines, *Econometrica*",
                   "Mortensen (1988), Matching: finding a partner for life or otherwise, *AJS*"],
         slides="week08_discrete_choice.pdf", nb="week08_discrete_choice.ipynb", ps="ps08.pdf", due="Sun, Feb 28"),
]


def copy(src_dir, name, dest_dir):
    src = src_dir / name
    if not src.exists():
        raise SystemExit(f"missing in econ204b: {src}")
    dest_dir.mkdir(exist_ok=True)
    dest = dest_dir / name
    if dest.exists():
        dest.chmod(0o644)          # an earlier copy may be read-only
    shutil.copyfile(src, dest)     # copy contents only, not the source's permissions
    dest.chmod(0o644)
    print(f"  copied {name}")


def post(n, src):
    w = next((w for w in WEEKS if w["n"] == n), None)
    if w is None:
        raise SystemExit(f"no week {n}; weeks are {[w['n'] for w in WEEKS]}")
    print(f"Posting week {n} from {src}")
    copy(src, w["slides"], BOOK / "files")
    if w["nb"]:
        copy(src / "notebooks", w["nb"], BOOK / "notebooks")
    if w["ps"]:
        copy(src / "problem_sets", w["ps"], BOOK / "files")


def posted(folder, name):
    return bool(name) and (BOOK / folder / name).exists()


def materials(w):
    out = []
    if posted("files", w["slides"]):
        out.append(f"[Slides](files/{w['slides']})")
    if posted("notebooks", w["nb"]):
        colab = f"https://colab.research.google.com/github/{REPO}/blob/main/notebooks/{w['nb']}"
        out.append(f"[Notebook](notebooks/{w['nb']}) ([Colab]({colab}))")
    if posted("files", w["ps"]):
        out.append(f"[Problem set {w['n']}](files/{w['ps']})")
    return " · ".join(out) if out else "Not posted yet."


def build_schedule():
    s = ["---", "title: Schedule", "---", "",
         "This is a rough guide; some things may be added and others left out as time allows. "
         "Materials appear here as they are posted. In the readings, LS is Ljungqvist and Sargent, "
         "and SLP is Stokey, Lucas and Prescott.", "",
         "| Week | Dates | Topic |", "|---|---|---|"]
    for w in WEEKS:
        t = f"**{w['topic']}**" if w["n"] == 5 else w["topic"]
        s.append(f"| {w['n']} | {w['dates']} | [{t}](#week-{w['n']}) |")
    s += ["| 9–10 | Mar 2, 4, 9, 11 | [Heterogeneous agents](#weeks-9-10) |",
          "| | **Mar 16** | **Final exam**, 8:00–11:00 am |", ""]
    for w in WEEKS:
        s += [f"(week-{w['n']})=", f"## Week {w['n']}: {w['topic']}", "",
              f"*{w['dates']}*. {w['desc']}", ""]
        if w["readings"]:
            s += ["**Readings**", ""] + [f"- {r}" for r in w["readings"]] + [""]
        s += [f"**Materials:** {materials(w)}", ""]
    s += ["(weeks-9-10)=", "## Weeks 9–10: Heterogeneous agents", "",
          "*Mar 2, 4, 9, 11*. Taught by Simon Margolin, who will post the readings and materials.", "",
          "## Final exam", "", "Tuesday, March 16, 8:00–11:00 am. Cumulative.", ""]
    (BOOK / "schedule.md").write_text("\n".join(s))
    print("Rebuilt schedule.md")


def build_assignments():
    s = ["---", "title: Assignments and Exams", "short_title: Assignments", "---", "",
         "Each problem set is due **on Canvas by 11:59 pm on the Sunday at the end of the week it covers**. "
         "Solutions are posted on Canvas the next day.", "",
         "| Assignment | Covers | Due |", "|---|---|---|"]
    for w in WEEKS:
        if w["ps"]:
            name = f"Problem set {w['n']}: {w['topic']}"
            if posted("files", w["ps"]):
                name = f"[{name}](files/{w['ps']})"
            s.append(f"| {name} | Week {w['n']} | {w['due']} |")
        if w["n"] == 5:
            s.append("| **Midterm:** in class, closed book, calculator allowed | Weeks 1–4 | **Thu, Feb 4** |")
    s += ["| **Final exam:** 8:00–11:00 am | Cumulative | **Tue, Mar 16** |", "",
          "## Handing in problem sets", "",
          "- Submit on Canvas: a PDF written in LaTeX, plus your code.",
          "- Problem sets are not graded for correctness, but they must be turned in.",
          "- Working in groups is encouraged. Write up your own answers.", "",
          "## Exams", "",
          "- **Midterm:** Thursday, February 4, in class. Closed book, calculator allowed. Covers weeks 1–4.",
          "- **Final:** Tuesday, March 16, 8:00–11:00 am. Cumulative.", ""]
    (BOOK / "assignments.md").write_text("\n".join(s))
    print("Rebuilt assignments.md")


def build_toc():
    """List posted notebooks in the site menu (myst.yml), in week order."""
    p = BOOK / "myst.yml"
    text = p.read_text()
    start, end = "    # BEGIN NOTEBOOKS (managed by post_week.py)\n", "    # END NOTEBOOKS\n"
    i, j = text.index(start) + len(start), text.index(end)
    nbs = [w["nb"] for w in WEEKS if posted("notebooks", w["nb"])]
    block = ""
    if nbs:
        block = "    - title: Notebooks\n      children:\n" + "".join(
            f"        - file: notebooks/{nb}\n" for nb in nbs)
    p.write_text(text[:i] + block + text[j:])
    print(f"Updated myst.yml ({len(nbs)} notebooks in menu)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("week", nargs="?", type=int, help="week to post (omit to only rebuild the pages)")
    ap.add_argument("--syllabus", action="store_true", help="also copy the latest syllabus PDF")
    ap.add_argument("--src", type=Path, default=DEFAULT_SRC, help="path to the econ204b repo")
    args = ap.parse_args()
    if args.week is not None:
        post(args.week, args.src)
    if args.syllabus:
        copy(args.src, "syllabus_204.pdf", BOOK / "files")
    build_schedule()
    build_assignments()
    build_toc()
