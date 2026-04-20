from .base import BaseCheck, CheckResult


class ExpressionCheck(BaseCheck):
    def run(self, rule):
        results = []
        expr = rule.get("expr", "")

        if "{" not in expr:
            results.append(CheckResult("SUGGESTION", "Expression has no label filters (too broad)"))

        if "==" in expr:
            results.append(CheckResult("SUGGESTION", "Avoid strict equality in alerts"))

        return results