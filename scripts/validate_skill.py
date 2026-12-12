#!/usr/bin/env python3
"""Dependency-free package sanity validator for this Agent Skill."""
from pathlib import Path
import re
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "## Use When", "## Do Not Use When", "## Operating Principles",
    "## Internal Thinking Framework", "## Core Loop", "## Response Contract",
    "## Edge Cases", "## References",
]
LINK_RE = re.compile(r"(?:`|\]\()((?:references|templates|evals|scripts)/[^`)\s#]+)")


def unquote(val: str) -> str:
    return val[1:-1] if len(val) >= 2 and val[0] == val[-1] and val[0] in ("'", '"') else val


def strip_inline_comment(val: str) -> str:
    in_quote = None
    escaped = False
    for i, ch in enumerate(val):
        if escaped:
            escaped = False
            continue
        if ch == "\\" and in_quote == '"':
            escaped = True
            continue
        if ch in ("'", '"') and (in_quote is None or in_quote == ch):
            in_quote = None if in_quote == ch else ch
        elif ch == "#" and in_quote is None and (i == 0 or val[i - 1].isspace()):
            return val[:i].rstrip()
    return val


def parse_frontmatter(raw_text: str):
    text = raw_text.replace("\r\n", "\n")
    match = re.match(r"^---[ \t]*\n(.*?)\n---[ \t]*(?:\n(.*))?$", text, re.DOTALL)
    if not match:
        return None, None, "invalid/missing frontmatter delimiters"
    front, body = match.group(1), match.group(2) or ""
    fields = {}
    current_key = None
    block_mode = False
    expect_nested = False
    for lineno, line in enumerate(front.splitlines(), start=2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if "\t" in line[: len(line) - len(line.lstrip())]:
            return None, None, f"tab indentation in YAML frontmatter (line {lineno})"
        if line[0] == " ":
            if current_key is None:
                return None, None, f"unexpected indented line in YAML (line {lineno})"
            s = line.strip()
            cleaned = s if block_mode else unquote(strip_inline_comment(s))
            is_list = cleaned == "-" or cleaned.startswith("- ")
            if expect_nested and not block_mode and not is_list and ":" not in cleaned:
                return None, None, f"invalid nested YAML line (line {lineno})"
            fields[current_key].append(cleaned)
            continue
        kv = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not kv:
            return None, None, f"invalid YAML line in frontmatter (line {lineno})"
        current_key, raw_val = kv.group(1), kv.group(2).strip()
        val = strip_inline_comment(raw_val)
        block_mode = val in (">", "|", ">-", "|-")
        expect_nested = (val == "")
        fields[current_key] = [] if (block_mode or expect_nested) else [unquote(val)]
    return fields, body, None


def validate_evals(eval_text: str):
    text = eval_text.replace("\r\n", "\n")
    raw_headings = re.findall(r"(?m)^### (SB-.*)$", text)
    matches = list(re.finditer(r"(?m)^### (SB-\d+):", text))
    if not matches:
        return 0, "no behavioral cases (### SB-###:) found in evals/test-cases.md"
    if len(raw_headings) != len(matches):
        return 0, "malformed eval case heading (expected '### SB-###: Title')"
    seen = set()
    for i, m in enumerate(matches):
        case_id = m.group(1)
        if case_id in seen:
            return 0, f"duplicate eval case ID: {case_id}"
        seen.add(case_id)
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        block = text[m.end():end]
        for label_re, label_name in [
            (r"(?m)^Prompt(?:\s+[A-Z])?:", "Prompt:"),
            (r"(?m)^Expected:", "Expected:"),
            (r"(?m)^Critical fail:", "Critical fail:"),
        ]:
            if not re.search(label_re, block):
                return 0, f"{case_id} missing required field '{label_name}'"
    return len(matches), None


def check_links_and_orphans(root: Path, body: str):
    md_files = [root / "SKILL.md", root / "README.md"]
    for sub in ("references", "templates", "evals"):
        sub_dir = root / sub
        if not sub_dir.is_dir() or not list(sub_dir.glob("*.md")):
            return f"FAIL: missing markdown files in {sub}/"
        md_files.extend(sorted(sub_dir.glob("*.md")))

    missing_links = [
        f"{doc.relative_to(root)} -> {rel}"
        for doc in md_files
        for rel in LINK_RE.findall(doc.read_text(encoding="utf-8"))
        if not (root / rel).exists()
    ]
    if missing_links:
        return "FAIL: missing linked resources: " + ", ".join(sorted(set(missing_links)))

    skill_refs = set(LINK_RE.findall(body))
    orphans = [
        f"{sub}/{f.name}"
        for sub in ("references", "templates")
        for f in sorted((root / sub).glob("*.md"))
        if f"{sub}/{f.name}" not in skill_refs
    ]
    if orphans:
        return "FAIL: unreferenced files in SKILL.md: " + ", ".join(orphans)
    return None


def validate_package(root: Path):
    skill_path = root / "SKILL.md"
    if not skill_path.is_file():
        return False, "FAIL: SKILL.md missing"
    raw = skill_path.read_text(encoding="utf-8")
    fields, body, err = parse_frontmatter(raw)
    if err:
        return False, f"FAIL: {err}"

    name_vals = [v for v in fields.get("name", []) if v]
    if len(name_vals) != 1 or not re.fullmatch(r"[a-z0-9-]+", name_vals[0]):
        return False, "FAIL: missing or invalid name"
    name = name_vals[0]
    if len(name) > 64 or name.startswith("-") or name.endswith("-") or "--" in name:
        return False, "FAIL: name violates common Agent Skills constraints"
    if name != root.name:
        return False, f"FAIL: name '{name}' does not match folder '{root.name}'"

    if not " ".join(v for v in fields.get("description", []) if v).strip():
        return False, "FAIL: missing or empty description"

    for heading in REQUIRED:
        if heading not in body:
            return False, f"FAIL: required section missing: {heading}"
    line_count = len(raw.replace("\r\n", "\n").splitlines())
    if line_count > 500:
        return False, "FAIL: SKILL.md exceeds 500 lines; move detail to references"

    for req_file in ["README.md", "CHANGELOG.md", "LICENSE", "evals/test-cases.md"]:
        if not (root / req_file).is_file():
            return False, f"FAIL: missing package file: {req_file}"

    link_err = check_links_and_orphans(root, body)
    if link_err:
        return False, link_err

    cases, eval_err = validate_evals((root / "evals/test-cases.md").read_text(encoding="utf-8"))
    if eval_err:
        return False, f"FAIL: {eval_err}"

    return True, (
        "PASS: metadata, sections, references, templates, evals, and package files.\n"
        f"Skill: {name} | SKILL.md lines: {line_count} | Behavioral cases: {cases}\n"
        "NOTE: sanity validation is not a host-compatibility test or behavioral benchmark."
    )


def run_self_tests():
    ok, msg = validate_package(ROOT)
    assert ok, f"Real repo failed: {msg}"

    # CRLF, trailing spaces, inline comments (preserving # inside quotes/URLs), lists, block |
    valid_fm = (
        "---  \r\n"
        "name: \"demo-skill\" # inline comment\r\n"
        "description: First line # trailing note\r\n"
        "  second line\r\n"
        "notes: | # folded/literal\r\n"
        "  line one\r\n"
        "url: https://example.com#section\r\n"
        "quoted_hash: \"keep # hash\"\r\n"
        "win_path: \"C:\\\\foo\\\\\" # trailing note\r\n"
        "metadata: # optional nested block\r\n"
        "  version: \"2.2.0\" # patch\r\n"
        "tags:\r\n"
        "  - arch\r\n"
        "  - security\r\n"
        "--- \r\n# Body\r\n"
    )
    fields, body, err = parse_frontmatter(valid_fm)
    assert err is None, f"Unexpected error: {err}"
    assert fields["name"] == ["demo-skill"]
    assert fields["description"] == ["First line", "second line"]
    assert fields["notes"] == ["line one"]
    assert fields["url"] == ["https://example.com#section"]
    assert fields["quoted_hash"] == ["keep # hash"]
    assert fields["win_path"] == ["C:\\\\foo\\\\"]
    assert fields["metadata"] == ['version: "2.2.0"']
    assert fields["tags"] == ["- arch", "- security"] and "Body" in body

    for bad in (
        "---\nname: demo-skill\ndescription: ok\n# Heading\n| a | b |\n|---|---|\n",
        "---\nmetadata:\n  not a key value\n---\n",
        "---\nname: demo\n\tbad: indent\n---\n",
    ):
        _, _, err = parse_frontmatter(bad)
        assert err is not None, f"Expected frontmatter error for:\n{bad}"

    _, err = validate_evals("### SB-001: A\nPrompt: x\nExpected: y\nCritical fail: z\n### SB-001: B\nPrompt: x\nExpected: y\nCritical fail: z\n")
    assert err and "duplicate" in err
    _, err = validate_evals("### SB-001: A\nPrompt: x\nExpected: y\nCritical fail: z\n### SB-002 Missing colon\n")
    assert err and "malformed" in err
    for missing_field, body_txt in [
        ("Prompt:", "### SB-001: A\nExpected: y\nCritical fail: z\n"),
        ("Expected:", "### SB-001: A\nPrompt: x\nCritical fail: z\n"),
        ("Critical fail:", "### SB-001: A\nPrompt: x\nExpected: y\n"),
    ]:
        _, err = validate_evals(body_txt)
        assert err and missing_field in err

    with tempfile.TemporaryDirectory() as tmp:
        pkg = Path(tmp) / "demo-skill"
        for d in ("references", "templates", "evals"):
            (pkg / d).mkdir(parents=True)
        for f in ("README.md", "LICENSE"):
            (pkg / f).write_text("ok\n", encoding="utf-8")
        (pkg / "CHANGELOG.md").write_text("- Removed `templates/deleted.md`\n", encoding="utf-8")
        (pkg / "references/r.md").write_text("See `templates/missing.md`\n", encoding="utf-8")
        (pkg / "templates/t.md").write_text("# T\n", encoding="utf-8")
        (pkg / "evals/test-cases.md").write_text("### SB-001: A\nPrompt: p\nExpected: e\nCritical fail: c\n", encoding="utf-8")
        sections = "\n".join(f"{h}\n" for h in REQUIRED)

        (pkg / "SKILL.md").write_text(
            "---\nname: \"demo-skill\"\ndescription:\n---\n" + sections + "\nUse `references/r.md` and `templates/t.md`.\n",
            encoding="utf-8",
        )
        ok, msg = validate_package(pkg)
        assert not ok and "description" in msg, f"Expected empty description failure, got: {msg}"

        (pkg / "SKILL.md").write_text(
            "---\r\nname: \"demo-skill\"\r\ndescription: >\r\n  Multi-line folded.\r\n---\r\n"
            + sections + "\nUse `references/r.md` and `templates/t.md`.\n",
            encoding="utf-8",
        )
        ok, msg = validate_package(pkg)
        assert not ok and "templates/missing.md" in msg, f"Expected broken ref failure, got: {msg}"

        (pkg / "references/r.md").write_text("Clean\n", encoding="utf-8")
        (pkg / "templates/orphan.md").write_text("# Orphan\n", encoding="utf-8")
        ok, msg = validate_package(pkg)
        assert not ok and "templates/orphan.md" in msg, f"Expected orphan failure, got: {msg}"

        (pkg / "templates/orphan.md").unlink()
        ok, msg = validate_package(pkg)
        assert ok, f"Expected clean temp package to pass, got: {msg}"

    print("SELF-TEST PASS: all validator checks verified.")
    return 0


def main():
    if "--self-test" in sys.argv[1:]:
        return run_self_tests()
    ok, msg = validate_package(ROOT)
    print(msg)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
