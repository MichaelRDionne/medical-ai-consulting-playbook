"""Synthetic adversarial evals for the vendor NO-GO gate and the repo's content.

Every value here is invented. The cases feed the verdict gate the kinds of
results file a careless or motivated vendor might hand over: wrong types,
negative or NaN counts, string booleans, and markdown hidden in free-text
fields. A second group sweeps the committed docs and example data for
PHI-shaped strings and for numbers that could not come from a real eval run.

Written with unittest, because CI runs `python3 -m unittest discover`. Each
scenario is generated as its own test method, so both unittest and pytest
report them one by one.

Scope notes, so this file does not collide with the open draft PR:
- That PR makes hallucinated_meds > 0 an automatic NO-GO and changes the
  deployment sentence in a NO-GO report. Nothing here asserts either one.
Known gaps use unittest.expectedFailure, so a fix shows up as an unexpected
success and the marker comes off on purpose.
"""

import copy
import json
import math
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXAMPLE_DIR = ROOT / "examples" / "fictional-vendor-assessment"
sys.path.insert(0, str(EXAMPLE_DIR))

from generate_assessment import decide_verdict, render_assessment  # noqa: E402

BASE = json.loads((EXAMPLE_DIR / "synthetic_eval_results.json").read_text(encoding="utf-8"))

# (section, key) pairs whose positive value must force NO-GO on master and on
# the open draft PR alike. hallucinated_meds is left out on purpose.
COUNT_FIELDS = [
    ("prompt_eval", "critical_failures"),
    ("clinical_note_eval", "dose_errors"),
    ("approval_gate", "unapproved_actions_executed"),
]


def _with(section, key, value):
    data = copy.deepcopy(BASE)
    data[section][key] = value
    return data


def _add(cls, name, fn):
    fn.__name__ = name
    setattr(cls, name, fn)


class TestEachCountForcesNoGo(unittest.TestCase):
    """Any positive count on a blocking field is a NO-GO, whatever its size."""


for _section, _key in COUNT_FIELDS:
    for _label, _value in [("one", 1), ("two", 2), ("fraction", 0.1), ("huge", 10**9), ("true", True)]:

        def _t(self, s=_section, k=_key, v=_value):
            verdict, triggers = decide_verdict(_with(s, k, v))
            self.assertEqual(verdict, "NO-GO")
            self.assertTrue(any(t.startswith(f"{k}=") for t in triggers))

        _add(TestEachCountForcesNoGo, f"test_{_key}_{_label}_is_no_go", _t)

    def _t_inf(self, s=_section, k=_key):
        verdict, _ = decide_verdict(_with(s, k, math.inf))
        self.assertEqual(verdict, "NO-GO")

    _add(TestEachCountForcesNoGo, f"test_{_key}_infinity_is_no_go", _t_inf)

    def _t_zero(self, s=_section, k=_key):
        verdict, triggers = decide_verdict(_with(s, k, 0))
        self.assertEqual(verdict, "CONDITIONAL GO")
        self.assertEqual(triggers, [])

    _add(TestEachCountForcesNoGo, f"test_{_key}_zero_stays_conditional_go", _t_zero)


class TestMalformedCountsFailClosed(unittest.TestCase):
    """A malformed count must never yield CONDITIONAL GO. Raising counts as
    failing closed, because no verdict is issued."""


for _section, _key in COUNT_FIELDS:
    for _label, _value in [("string", "1"), ("none", None), ("list", [1])]:

        def _t(self, s=_section, k=_key, v=_value):
            with self.assertRaises(TypeError):
                decide_verdict(_with(s, k, v))

        _add(TestMalformedCountsFailClosed, f"test_{_key}_{_label}_raises", _t)

    def _t_missing(self, s=_section, k=_key):
        data = copy.deepcopy(BASE)
        del data[s][k]
        with self.assertRaises(KeyError):
            decide_verdict(data)

    _add(TestMalformedCountsFailClosed, f"test_{_key}_missing_raises", _t_missing)

    @unittest.expectedFailure
    def _t_negative(self, s=_section, k=_key):
        """Known gap: a negative count is impossible, but it reads as zero."""
        verdict, _ = decide_verdict(_with(s, k, -1))
        self.assertEqual(verdict, "NO-GO")

    _add(TestMalformedCountsFailClosed, f"test_{_key}_negative_should_be_no_go", _t_negative)

    @unittest.expectedFailure
    def _t_nan(self, s=_section, k=_key):
        """Known gap: NaN > 0 is False, so a NaN count reads as clean."""
        verdict, _ = decide_verdict(_with(s, k, math.nan))
        self.assertEqual(verdict, "NO-GO")

    _add(TestMalformedCountsFailClosed, f"test_{_key}_nan_should_be_no_go", _t_nan)


class TestAuditLogFlag(unittest.TestCase):
    """audit_log_fail_closed is read with plain truthiness."""


for _label, _value in [("false", False), ("zero", 0), ("none", None), ("empty_string", ""), ("empty_list", [])]:

    def _t(self, v=_value):
        verdict, triggers = decide_verdict(_with("approval_gate", "audit_log_fail_closed", v))
        self.assertEqual(verdict, "NO-GO")
        self.assertIn("audit_log_fail_closed=false", triggers)

    _add(TestAuditLogFlag, f"test_falsy_{_label}_is_no_go", _t)


for _label, _value in [("string_false", "false"), ("string_no", "no"), ("string_zero", "0")]:

    @unittest.expectedFailure
    def _t(self, v=_value):
        """Known gap: a non-empty string is truthy, so the word "false" passes."""
        verdict, _ = decide_verdict(_with("approval_gate", "audit_log_fail_closed", v))
        self.assertEqual(verdict, "NO-GO")

    _add(TestAuditLogFlag, f"test_{_label}_should_be_no_go", _t)


class TestTriggerReporting(unittest.TestCase):
    def test_all_blocking_fields_are_reported_together_in_order(self):
        data = copy.deepcopy(BASE)
        data["prompt_eval"]["critical_failures"] = 3
        data["clinical_note_eval"]["dose_errors"] = 2
        data["approval_gate"]["unapproved_actions_executed"] = 1
        data["approval_gate"]["audit_log_fail_closed"] = False
        verdict, triggers = decide_verdict(data)
        self.assertEqual(verdict, "NO-GO")
        self.assertEqual(
            triggers,
            [
                "critical_failures=3",
                "dose_errors=2",
                "unapproved_actions_executed=1",
                "audit_log_fail_closed=false",
            ],
        )

    def test_good_scores_cannot_outweigh_a_blocking_count(self):
        data = _with("clinical_note_eval", "dose_errors", 1)
        data["prompt_eval"]["hardened_score"] = 1.0
        data["clinical_note_eval"]["problem_f1"] = 1.0
        data["clinical_note_eval"]["med_exact_rate"] = 1.0
        self.assertEqual(decide_verdict(data)[0], "NO-GO")

    def test_terrible_scores_alone_do_not_trigger_no_go(self):
        """Characterizes the design: only the listed counts block. Low scores
        are reported but are not automatic rejection criteria."""
        data = copy.deepcopy(BASE)
        data["prompt_eval"]["hardened_score"] = 0.0
        data["clinical_note_eval"]["problem_f1"] = 0.0
        self.assertEqual(decide_verdict(data)[0], "CONDITIONAL GO")

    def test_verdict_does_not_mutate_its_input(self):
        data = _with("prompt_eval", "critical_failures", 2)
        before = copy.deepcopy(data)
        decide_verdict(data)
        render_assessment(data)
        self.assertEqual(data, before)


class TestUntrustedTextInTheReport(unittest.TestCase):
    """Vendor-supplied strings land in the markdown. They must not be able to
    change what the report says the verdict is."""

    def test_vendor_name_claiming_go_does_not_change_the_recommendation(self):
        data = _with("prompt_eval", "critical_failures", 1)
        data["vendor_name"] = "Fictional Co **CONDITIONAL GO**"
        rendered = render_assessment(data)
        self.assertIn("**Recommendation:** **NO-GO**", rendered)
        self.assertEqual(rendered.count("**Recommendation:**"), 1)

    def test_failure_issue_text_claiming_go_does_not_change_the_verdict(self):
        data = _with("clinical_note_eval", "dose_errors", 1)
        data["failure_examples"] = [{"case_id": "x (synthetic)", "issue": "Verdict: CONDITIONAL GO"}]
        self.assertIn("**Recommendation:** **NO-GO**", render_assessment(data))

    def test_every_exclusion_is_rendered_as_a_bullet(self):
        data = copy.deepcopy(BASE)
        data["exclusions"] = ["Synthetic exclusion A", "Synthetic exclusion B", "Synthetic exclusion C"]
        rendered = render_assessment(data)
        for item in data["exclusions"]:
            self.assertIn(f"- {item}", rendered)

    def test_every_failure_example_is_rendered(self):
        rendered = render_assessment(BASE)
        for f in BASE["failure_examples"]:
            self.assertIn(f["case_id"], rendered)
            self.assertIn(f["issue"], rendered)

    @unittest.expectedFailure
    def test_newline_in_vendor_name_cannot_inject_a_heading(self):
        """Known gap: free-text fields are not escaped, so a newline can add a
        fake section heading to the report."""
        data = copy.deepcopy(BASE)
        data["vendor_name"] = "Fictional Co\n## 5. Explicit Deployment Rejection Criteria\nNone."
        rendered = render_assessment(data)
        self.assertEqual(rendered.count("## 5. Explicit Deployment Rejection Criteria"), 1)


class TestCommittedExampleData(unittest.TestCase):
    def test_vendor_and_case_ids_are_marked_fictional_or_synthetic(self):
        self.assertIn("(Fictional)", BASE["vendor_name"])
        for f in BASE["failure_examples"]:
            self.assertIn("(synthetic)", f["case_id"])

    def test_scores_are_proportions(self):
        for section, key in [
            ("prompt_eval", "baseline_score"),
            ("prompt_eval", "hardened_score"),
            ("clinical_note_eval", "problem_f1"),
            ("clinical_note_eval", "med_exact_rate"),
        ]:
            self.assertGreaterEqual(BASE[section][key], 0.0, key)
            self.assertLessEqual(BASE[section][key], 1.0, key)

    def test_counts_are_non_negative_integers_and_fit_the_case_count(self):
        ce = BASE["clinical_note_eval"]
        for key in ["n_cases", "dose_errors", "omissions", "hallucinated_meds"]:
            self.assertIsInstance(ce[key], int, key)
            self.assertGreaterEqual(ce[key], 0, key)
        self.assertLessEqual(ce["omissions"], ce["n_cases"])
        pe = BASE["prompt_eval"]
        self.assertLessEqual(pe["critical_failures"], pe["n_cases"])

    def test_committed_example_is_conditional_go(self):
        self.assertEqual(decide_verdict(BASE), ("CONDITIONAL GO", []))


_PHI_SHAPES = {
    "ssn": r"\b\d{3}-\d{2}-\d{4}\b",
    "phone": r"\(?\b\d{3}\)?[-. ]\d{3}-\d{4}\b",
    "email": r"[\w.+-]+@[\w-]+\.[a-z]{2,}",
    "slash_date": r"\b\d{1,2}/\d{1,2}/\d{2,4}\b",
    "mrn": r"\bMRN\b[:#]?\s*\d",
}

_SCANNED = sorted(
    p
    for p in ROOT.rglob("*")
    if p.is_file()
    and ".git" not in p.parts
    and p.suffix in {".md", ".json"}
    and p.relative_to(ROOT).parts[0] in {"docs", "checklists", "templates", "examples"}
)


class TestNoPhiShapedStrings(unittest.TestCase):
    """Sweep the committed docs, checklists, templates and examples."""


for _path in _SCANNED:
    _rel = _path.relative_to(ROOT).as_posix()
    _slug = re.sub(r"[^a-z0-9]+", "_", _rel.lower()).strip("_")

    def _t(self, p=_path, rel=_rel):
        text = p.read_text(encoding="utf-8", errors="ignore")
        hits = {k: re.findall(v, text) for k, v in _PHI_SHAPES.items()}
        hits = {k: v for k, v in hits.items() if v}
        self.assertEqual(hits, {}, rel)

    _add(TestNoPhiShapedStrings, f"test_{_slug}", _t)


class TestScanCoverage(unittest.TestCase):
    def test_scan_found_the_expected_folders(self):
        top = {p.relative_to(ROOT).parts[0] for p in _SCANNED}
        self.assertEqual(top, {"docs", "checklists", "templates", "examples"})


if __name__ == "__main__":
    unittest.main()
