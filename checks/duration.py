from .base import BaseCheck, CheckResult


class DurationCheck(BaseCheck):
    def run(self, rule):
        results = []
        duration = rule.get("for")

        if not duration:
            results.append(CheckResult("WARNING", "Missing 'for' duration (may cause flapping)"))
        else:
            if duration.endswith("s"):
                seconds = int(duration[:-1])
                if seconds < 60:
                    results.append(CheckResult("WARNING", f"'for' duration too short ({duration})"))

        return results