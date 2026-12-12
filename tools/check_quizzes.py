"""Checks the self-check quizzes for consistency.

    python tools/check_quizzes.py

For every modules/m*/quiz/ and modules/phase_gates/ (phase gates and skip tests):
  * questions are tagged **<ID>.** (e.g. **M1-R03.**, **M0B-A02.**, **PA-07.**, **SB-04.**)
  * module quizzes have the sections "## Self-check 1 — Readiness", "## Self-check 2 — Apply"
    and "## Explain to your mentor"
  * every question id has exactly one answer in the answers file, and vice versa
  * ids of each series (e.g. M3-R, M3-A, PA-) are numbered 01, 02, ... in order of appearance, in both files
  * every answer points to a resource ("See: <links.yaml id>") that exists
  * answers stay short (no teaching prose): at most MAX_ANSWER_CHARS before the pointer

Basic tier and deep dive (module READMEs, module quizzes and phase gates):
  * every module README has the effort header ("**Effort:** basic ~N days"), "### Basic reading",
    "### Deep-dive reading", "### Basic" and "### Deep dive"
  * a question not tagged *(deep dive)* must not point to a resource that the module lists only under its
    Deep-dive reading (for phase gates: a resource that no module lists under its Basic reading)
"""

import re
import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[1]
ID = re.compile(r"\*\*((?:M\d[A-Z]?-[RA]|P[A-D]-|S[A-D]-)\d{2})\.\*\*")
MAX_ANSWER_CHARS = 220
DEEP_TAG = "*(deep dive)*"
URL = re.compile(r"https?://[^\s<>()\[\]\"'`]+")
TIER_HEADINGS = ["### Basic reading", "### Deep-dive reading", "\n### Basic\n", "\n### Deep dive\n"]
EFFORT = re.compile(r"\*\*Effort:\*\* basic ~(\d+(?:\.\d+)?) days?")
SECTIONS = ["## Self-check 1 — Readiness", "## Self-check 2 — Apply", "## Explain to your mentor"]


def link_ids() -> set[str]:
    return {link["id"] for link in yaml.safe_load((REPO / "resources" / "links.yaml").read_text())["links"]}


def url_ids() -> dict[str, str]:
    links = yaml.safe_load((REPO / "resources" / "links.yaml").read_text())["links"]
    return {link["url"].rstrip("/"): link["id"] for link in links}


def section(text: str, heading: str) -> str:
    """Text from a '### heading' line to the next '## ' or '### ' heading."""
    start = text.index(heading) + len(heading)
    nxt = re.search(r"^#{2,3} ", text[start:], re.MULTILINE)
    return text[start : start + nxt.start()] if nxt else text[start:]


def reading_ids(readme: Path, urls: dict[str, str]) -> tuple[set[str], set[str]]:
    """(ids under Basic reading, ids under Deep-dive reading) of a module README."""
    text = readme.read_text(encoding="utf-8")
    found = []
    for heading in ("### Basic reading", "### Deep-dive reading"):
        found.append({urls[u.rstrip("/.,;")] for u in URL.findall(section(text, heading)) if u.rstrip("/.,;") in urls})
    return found[0], found[1]


OTHER_DEEP = re.compile(r"module \d+b?'?s? deep[ -]dive", re.IGNORECASE)


def check_readme_tiers(readme: Path) -> list[str]:
    text = readme.read_text(encoding="utf-8")
    rel = readme.relative_to(REPO)
    errs = [f"{rel}: missing '{h.strip()}'" for h in TIER_HEADINGS if h not in text]
    if not EFFORT.search(text):
        errs.append(f"{rel}: missing effort header '**Effort:** basic ~N days'")
    # Deep dives are independent: each names what it needs, and that is basic work only.
    deep = section(text, "\n### Deep dive\n") if "\n### Deep dive\n" in text else ""
    if deep and "**Needs:**" not in deep:
        errs.append(f"{rel}: the deep dive has no '**Needs:**' line")
    for m in OTHER_DEEP.finditer(deep):
        errs.append(f"{rel}: the deep dive depends on '{m.group(0)}'; a deep dive needs only the basic tier")
    return errs


RECALL = re.compile(
    r"\baccording to\b|\bstands? for\b|\b(?:is|are) (?:this|it|they) called\b|\brecommends?\b", re.IGNORECASE
)


def check_style(questions: Path) -> list[str]:
    """Questions test knowledge, not memory: no 'what does X stand for', 'according to <author>' and the like."""
    errs = []
    for line in questions.read_text(encoding="utf-8").splitlines():
        m = ID.search(line)
        if m and RECALL.search(line):
            errs.append(
                f"{questions.relative_to(REPO)}: {m.group(1)} asks for recall ('{RECALL.search(line).group(0)}'); "
                "ask the trainee to use the idea instead (predict, derive, diagnose, explain a result)"
            )
    return errs


def deep_tagged(questions: Path) -> set[str]:
    out = set()
    for line in questions.read_text(encoding="utf-8").splitlines():
        m = ID.search(line)
        if m and line[m.end() :].lstrip().startswith(DEEP_TAG):
            out.add(m.group(1))
    return out


def check_basic_pointers(questions: Path, answer_file: Path, deep_only: set[str], where: str) -> list[str]:
    """Basic (untagged) questions must not point to deep-dive-only reading."""
    errs = []
    tagged = deep_tagged(questions)
    for i, lines in answers(answer_file).items():
        m = re.search(r"See:\s*([a-z0-9_]+)", lines[0])
        if m and i not in tagged and m.group(1) in deep_only:
            errs.append(
                f"{answer_file.relative_to(REPO)}: {i} is a basic question but points to '{m.group(1)}', which is "
                f"deep-dive reading only ({where}): tag the question {DEEP_TAG} or move the reading to Basic"
            )
    return errs


def answers(path: Path) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = ID.search(line)
        if m:
            out.setdefault(m.group(1), []).append(line[m.end() :].strip())
    return out


def check_order(path: Path, found: list[str]) -> list[str]:
    """Ids of each series must appear as 01, 02, ... (strictly increasing and contiguous)."""
    series: dict[str, list[int]] = {}
    for i in found:
        series.setdefault(i[:-2], []).append(int(i[-2:]))
    return [
        f"{path.relative_to(REPO)}: {prefix} ids out of order or not contiguous: {nums}"
        for prefix, nums in series.items()
        if nums != list(range(1, len(nums) + 1))
    ]


def check_pair(questions: Path, answer_file: Path, ids: set[str], module: bool) -> list[str]:
    errs = []
    rel = questions.relative_to(REPO)
    if not answer_file.exists():
        return [f"{rel}: missing {answer_file.name}"]
    text = questions.read_text(encoding="utf-8")
    if module:
        for s in SECTIONS:
            if s not in text:
                errs.append(f"{rel}: missing section '{s}'")
    q_ids = ID.findall(text)
    dup = {i for i in q_ids if q_ids.count(i) > 1}
    if dup:
        errs.append(f"{rel}: duplicate question ids {sorted(dup)}")
    if module and (not any("-R" in i for i in q_ids) or not any("-A" in i for i in q_ids)):
        errs.append(f"{rel}: needs both readiness (R) and apply (A) questions")
    ans = answers(answer_file)
    if not dup:
        errs += check_order(questions, q_ids)
    errs += check_order(answer_file, list(ans))  # dicts keep order of first appearance
    for i in sorted(set(q_ids) - ans.keys()):
        errs.append(f"{rel}: question {i} has no answer")
    for i in sorted(ans.keys() - set(q_ids)):
        errs.append(f"{answer_file.relative_to(REPO)}: answer {i} has no question")
    for i, lines in ans.items():
        if len(lines) > 1:
            errs.append(f"{answer_file.relative_to(REPO)}: {i} answered {len(lines)} times")
        body = lines[0]
        m = re.search(r"See:\s*([a-z0-9_]+)", body)
        if not m:
            errs.append(f"{answer_file.relative_to(REPO)}: {i} has no 'See: <resource id>' pointer")
            continue
        if m.group(1) not in ids:
            errs.append(f"{answer_file.relative_to(REPO)}: {i} points to unknown resource '{m.group(1)}'")
        if len(body[: m.start()]) > MAX_ANSWER_CHARS:
            errs.append(f"{answer_file.relative_to(REPO)}: {i} answer too long (keep it to the answer + pointer)")
    return errs


def main() -> int:
    ids = link_ids()
    urls = url_ids()
    errs = []
    count = 0
    all_basic: set[str] = set()
    all_deep: set[str] = set()
    for module in sorted((REPO / "modules").glob("m[0-9]*_*")):
        q = module / "quiz" / "self_check.md"
        if not q.exists():
            errs.append(f"{module.name}: missing quiz/self_check.md")
            continue
        answers_file = module / "quiz" / "self_check_answers.md"
        errs += check_pair(q, answers_file, ids, module=True)
        errs += check_style(q)
        readme_errs = check_readme_tiers(module / "README.md")
        errs += readme_errs
        if not readme_errs:
            basic, deep = reading_ids(module / "README.md", urls)
            all_basic |= basic
            all_deep |= deep
            if answers_file.exists():
                errs += check_basic_pointers(q, answers_file, deep - basic, module.name)
        count += 1
    gates = REPO / "modules" / "phase_gates"
    for gate in sorted(gates.glob("phase_?.md")) + sorted(gates.glob("skip_?.md")):
        answers_file = gate.with_name(gate.stem + "_answers.md")
        errs += check_pair(gate, answers_file, ids, module=False)
        errs += check_style(gate)
        if gate.stem.startswith("phase_") and answers_file.exists():
            errs += check_basic_pointers(gate, answers_file, all_deep - all_basic, "in every module")
        count += 1
    for e in errs:
        print("ERROR", e)
    print(f"{count} quizzes checked, {len(errs)} errors")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
