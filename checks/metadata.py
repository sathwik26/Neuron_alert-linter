from .base import BaseCheck, CheckResult


class MetadataCheck(BaseCheck):
    def run(self, rule):
        results = []
        annotations = rule.get("annotations", {})

        if "summary" not in annotations:
            results.append(CheckResult("ERROR", "Missing 'summary' in annotations"))

        if "description" not in annotations:
            results.append(CheckResult("WARNING", "Missing 'description' in annotations"))

        if "runbook_url" not in annotations:
            results.append(CheckResult("SUGGESTION", "Consider adding 'runbook_url'"))

        return results