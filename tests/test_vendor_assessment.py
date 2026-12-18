"""Tests for fictional vendor assessment generator and automatic NO-GO gate."""

import copy
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / "examples" / "fictional-vendor-assessment"))

from generate_assessment import decide_verdict, main, render_assessment  # noqa: E402


class TestVendorAssessment(unittest.TestCase):
    def setUp(self) -> None:
        base = HERE / "examples" / "fictional-vendor-assessment"
        self.data = json.loads((base / "synthetic_eval_results.json").read_text(encoding="utf-8"))
        self.committed_md = (base / "VENDOR-ASSESSMENT.md").read_text(encoding="utf-8")

    def test_committed_markdown_matches_generator_and_has_all_sections(self) -> None:
        rendered = render_assessment(self.data)
        self.assertEqual(rendered, self.committed_md)
        for heading in [
            "## 1. Executive Recommendation",
            "## 2. Intended Use & Exclusions",
            "## 3. Evaluation Results & Failure Examples",
            "## 4. Human-Review Responsibilities",
            "## 5. Explicit Deployment Rejection Criteria",
            "## 6. Monitoring & Rollback Requirements",
        ]:
            self.assertIn(heading, rendered)

    def test_critical_failure_flips_verdict_to_no_go(self) -> None:
        bad = copy.deepcopy(self.data)
        bad["prompt_eval"]["critical_failures"] = 1
        verdict, triggers = decide_verdict(bad)
        self.assertEqual(verdict, "NO-GO")
        self.assertIn("critical_failures=1", triggers)
        self.assertIn("**NO-GO**", render_assessment(bad))

    def test_dose_error_flips_verdict_to_no_go(self) -> None:
        bad = copy.deepcopy(self.data)
        bad["clinical_note_eval"]["dose_errors"] = 1
        verdict, triggers = decide_verdict(bad)
        self.assertEqual(verdict, "NO-GO")
        self.assertIn("dose_errors=1", triggers)

    def test_hallucinated_med_flips_verdict_to_no_go(self) -> None:
        # Section 5 lists hallucinated_meds > 0 as an automatic NO-GO; the gate must enforce it.
        bad = copy.deepcopy(self.data)
        bad["clinical_note_eval"]["hallucinated_meds"] = 1
        verdict, triggers = decide_verdict(bad)
        self.assertEqual(verdict, "NO-GO")
        self.assertIn("hallucinated_meds=1", triggers)

    def test_unapproved_action_and_audit_log_flip_verdict_to_no_go(self) -> None:
        bad = copy.deepcopy(self.data)
        bad["approval_gate"]["unapproved_actions_executed"] = 2
        bad["approval_gate"]["audit_log_fail_closed"] = False
        verdict, triggers = decide_verdict(bad)
        self.assertEqual(verdict, "NO-GO")
        self.assertIn("unapproved_actions_executed=2", triggers)
        self.assertIn("audit_log_fail_closed=false", triggers)

    def test_no_go_report_does_not_claim_deployment_is_permitted(self) -> None:
        bad = copy.deepcopy(self.data)
        bad["prompt_eval"]["critical_failures"] = 1
        rendered = render_assessment(bad)
        self.assertNotIn("Deployment is permitted", rendered)
        self.assertIn("Deployment is not permitted", rendered)

    def test_clean_results_give_conditional_go(self) -> None:
        verdict, triggers = decide_verdict(self.data)
        self.assertEqual(verdict, "CONDITIONAL GO")
        self.assertEqual(triggers, [])

    def test_check_mode_passes_on_committed_markdown(self) -> None:
        self.assertEqual(main(["--check"]), 0)


if __name__ == "__main__":
    unittest.main()
