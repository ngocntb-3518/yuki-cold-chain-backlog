import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from swp_model import HOURS_PER_SWP, SWP_BY_PRODUCT, hours_of, leaves, review_sample, score, swp_of  # noqa: E402


def leaf(iid, s, c, **extra):
    base = {"id": iid, "title": iid, "scope": s, "complexity": c, "acceptance": ["a", "b"], "why_scope": "x", "why_complexity": "y"}
    base.update(extra)
    return base


def doc(*issues):
    return {"epic": {"id": "E01", "title": "t"}, "issues": list(issues)}


class SwpModelTest(unittest.TestCase):
    def test_every_scope_complexity_pair_maps_to_a_fibonacci_value(self):
        fib = {1, 2, 3, 5, 8, 13, 21}
        for s in range(1, 6):
            for c in range(1, 6):
                self.assertIn(swp_of(s, c), fib)
        self.assertEqual(set(SWP_BY_PRODUCT.values()) - fib, set())

    def test_mapping_is_monotonic(self):
        products = sorted(SWP_BY_PRODUCT)
        values = [SWP_BY_PRODUCT[p] for p in products]
        self.assertEqual(values, sorted(values))

    def test_hours_use_single_convention(self):
        self.assertEqual(hours_of(5), 5 * HOURS_PER_SWP)

    def test_subissue_rollup_and_leaf_totals(self):
        issue = leaf("E01-01", 1, 1, subs=[leaf("E01-01a", 2, 2), leaf("E01-01b", 3, 1)])
        docs, problems = score([doc(issue)])
        self.assertEqual(issue["swp"], 2 + 2)
        self.assertEqual(sum(l["swp"] for _, _, l in leaves(docs)), 4)
        self.assertEqual([p for p in problems if p[1] == "ERROR"], [])

    def test_caps_are_errors(self):
        big_issue = leaf("E01-01", 4, 4)  # product 16 -> 13 SWP, above the issue cap of 8
        big_sub = leaf("E01-02", 1, 1, subs=[leaf("E01-02a", 3, 4)])  # product 12 -> 8 SWP, above sub cap of 5
        _, problems = score([doc(big_issue, big_sub)])
        messages = {p[0] for p in problems if p[1] == "ERROR"}
        self.assertEqual(messages, {"E01-01", "E01-02a"})

    def test_invalid_scores_and_duplicates_and_bad_dependency(self):
        _, problems = score([doc(leaf("E01-01", 0, 3), leaf("E01-01", 2, 2, depends_on=["E09-99"]))])
        text = " | ".join(p[2] for p in problems)
        self.assertIn("1-5", text)
        self.assertIn("trùng", text)
        self.assertIn("E09-99", text)

    def test_large_leaf_gets_split_hint(self):
        _, problems = score([doc(leaf("E01-01", 3, 3))])  # product 9 -> 5 SWP
        self.assertTrue(any("tách sub-issue" in p[2] for p in problems))

    def test_review_sample_is_deterministic_and_includes_constraints(self):
        items = [leaf("E01-%02d" % i, 2, 2) for i in range(1, 6)] + [leaf("E01-09", 2, 3, constraint="giờ lái 2024")]
        docs1, _ = score([doc(*items)])
        first = [l["id"] for _, _, l in review_sample(docs1)]
        docs2, _ = score([doc(*[dict(i) for i in items])])
        self.assertEqual(first, [l["id"] for _, _, l in review_sample(docs2)])
        self.assertEqual(first[0], "E01-09")

    def test_parent_total_over_cap_is_an_error(self):
        parent = leaf("E01-01", 1, 1, subs=[leaf("E01-01a", 3, 3), leaf("E01-01b", 3, 3)])  # 5 + 5 = 10 > 8
        _, problems = score([doc(parent)])
        self.assertTrue(any(p[0] == "E01-01" and p[1] == "ERROR" and "tổng sub-issue" in p[2] for p in problems))

    def test_parent_total_at_cap_is_fine(self):
        parent = leaf("E01-01", 1, 1, subs=[leaf("E01-01a", 2, 2), leaf("E01-01b", 3, 3)])  # 3 + 5 = 8
        _, problems = score([doc(parent)])
        self.assertFalse(any("tổng sub-issue" in p[2] for p in problems))

    def test_dependency_cycle_is_an_error(self):
        a = leaf("E01-01", 2, 2, depends_on=["E01-02a"])
        b = leaf("E01-02", 1, 1, subs=[leaf("E01-02a", 2, 2)], depends_on=["E01-01"])
        _, problems = score([doc(a, b)])
        self.assertTrue(any("vòng phụ thuộc" in p[2] for p in problems if p[1] == "ERROR"))

    def test_acyclic_graph_has_no_cycle_error(self):
        a = leaf("E01-01", 2, 2)
        b = leaf("E01-02", 2, 2, depends_on=["E01-01"])
        _, problems = score([doc(a, b)])
        self.assertFalse(any("vòng phụ thuộc" in p[2] for p in problems))


if __name__ == "__main__":
    unittest.main()
