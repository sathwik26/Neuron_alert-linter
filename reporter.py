def print_report(results):
    total_errors = total_warnings = total_suggestions = 0

    for alert_name, issues in results.items():
        print(f"\n🔔 Alert: {alert_name}")

        for issue in issues:
            if issue.level == "ERROR":
                total_errors += 1
            elif issue.level == "WARNING":
                total_warnings += 1
            else:
                total_suggestions += 1

            icon = {
                "ERROR": "❌",
                "WARNING": "⚠️",
                "SUGGESTION": "💡"
            }.get(issue.level, "-")

            print(f"  {icon} [{issue.level}] {issue.message}")

    print("\n📊 Summary:")
    print(f"  ❌ Errors: {total_errors}")
    print(f"  ⚠️ Warnings: {total_warnings}")
    print(f"  💡 Suggestions: {total_suggestions}")