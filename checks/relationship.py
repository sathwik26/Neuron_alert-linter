from .base import CheckResult


class RelationshipCheck:
    def run(self, rules):
        results = {}

        for i, rule1 in enumerate(rules):
            name1 = rule1.get("alert")
            expr1 = rule1.get("expr", "")

            for j, rule2 in enumerate(rules):
                if i >= j:
                    continue

                name2 = rule2.get("alert")
                expr2 = rule2.get("expr", "")

                # naive check: same metric keyword
                if expr1.split(">")[0].strip() == expr2.split(">")[0].strip():
                    results.setdefault(name1, []).append(
                        CheckResult("SUGGESTION", f"Related alert found: {name2}")
                    )

        return results