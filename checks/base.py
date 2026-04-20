class CheckResult:
    def __init__(self, level, message):
        self.level = level  # "ERROR", "WARNING", "SUGGESTION"
        self.message = message


class BaseCheck:
    def run(self, rule):
        raise NotImplementedError