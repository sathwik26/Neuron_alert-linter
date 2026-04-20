from .base import BaseCheck, CheckResult


class LabelCheck(BaseCheck):
    def run(self, rule):
        results = []
        labels = rule.get("labels", {})

        severity = labels.get("severity")

        if not severity:
            results.append(CheckResult("ERROR", "Missing 'severity' label"))
        elif severity not in ["info", "warning", "critical"]:
            results.append(CheckResult("WARNING", f"Invalid severity: {severity}"))

        return results