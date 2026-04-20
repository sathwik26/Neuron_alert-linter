import argparse
from parser import load_rules
from reporter import print_report

from checks.metadata import MetadataCheck
from checks.duration import DurationCheck
from checks.expression import ExpressionCheck
from checks.labels import LabelCheck
from checks.duplicates import DuplicateAlertCheck
from checks.severity_consistency import SeverityConsistencyCheck
from checks.relationship import RelationshipCheck


def main():
    cli_parser = argparse.ArgumentParser(
        description="Prometheus Alert Linter"
    )
    cli_parser.add_argument(
        "path",
        help="Path to YAML file or directory"
    )

    args = cli_parser.parse_args()

    # Load all rules
    rules = load_rules(args.path)

    # Initialize checks
    rule_checks = [
        MetadataCheck(),
        DurationCheck(),
        ExpressionCheck(),
        LabelCheck(),
        DuplicateAlertCheck(),
        SeverityConsistencyCheck()
    ]

    results = {}

    # Run rule-level checks
    for rule in rules:
        alert_name = rule.get("alert", "Unnamed Alert")

        # IMPORTANT FIX: don't overwrite existing results
        results.setdefault(alert_name, [])

        for check in rule_checks:
            try:
                issues = check.run(rule)
                results[alert_name].extend(issues)
            except Exception as e:
                results[alert_name].append(
                    # fail-safe so tool never crashes
                    type("Err", (), {
                        "level": "ERROR",
                        "message": f"Check {check.__class__.__name__} failed: {str(e)}"
                    })()
                )

    # 🔥 NEW: Run cross-alert relationship analysis
    relationship_check = RelationshipCheck()
    relationship_results = relationship_check.run(rules)

    for alert_name, issues in relationship_results.items():
        results.setdefault(alert_name, [])
        results[alert_name].extend(issues)

    # Print final report
    print_report(results)


if __name__ == "__main__":
    main()