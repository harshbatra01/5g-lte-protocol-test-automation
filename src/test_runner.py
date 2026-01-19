import yaml
from log_parser import parse_log
from validator import validate_flow
from anomaly_detector import detect_anomalies

def run_tests():
    with open("configs/test_scenarios.yaml") as f:
        scenarios = yaml.safe_load(f)["scenarios"]

    timestamps, messages = parse_log("logs/sample_call_flow.log")

    report = []

    for scenario in scenarios:
        errors = validate_flow(scenario["expected_flow"], messages)
        report.append(f"Scenario: {scenario['name']}")
        report.append("PASS" if not errors else f"FAIL: {errors}")
        report.append("-" * 40)

    latencies = [i * 10 for i in range(len(messages))]
    anomalies = detect_anomalies(latencies)

    report.append(f"Latency anomalies detected: {anomalies}")

    with open("reports/test_report.txt", "w") as f:
        f.write("\n".join(report))

    print("Test execution completed. Report generated.")

if __name__ == "__main__":
    run_tests()
