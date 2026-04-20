from .base import BaseCheck, CheckResult


class DuplicateAlertCheck(BaseCheck):
    def __init__(self):
        self.seen = set()

    def run(self, rule):
        results = []
        alert_name = rule.get("alert")

        if alert_name in self.seen:
            results.append(CheckResult("ERROR", f"Duplicate alert name: {alert_name}"))
        else:
            self.seen.add(alert_name)

        return results