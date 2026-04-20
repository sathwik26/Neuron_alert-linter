from .base import BaseCheck, CheckResult


class SeverityConsistencyCheck(BaseCheck):
    def run(self, rule):
        results = []

        name = rule.get("alert", "").lower()
        severity = rule.get("labels", {}).get("severity", "").lower()

        if "critical" in name and severity != "critical":
            results.append(CheckResult("WARNING", "Alert name suggests critical but severity is not critical"))

        return results