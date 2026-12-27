
import json
from pathlib import Path
from statistics import mean


def calculate_metrics(results):
    total = len(results)

    completed = [
        result for result in results
        if result.get("status") in ["PASS", "FAIL"]
    ]

    blocked = sum(
        1 for result in results
        if result.get("status") == "BLOCKED"
    )

    errors = sum(
        1 for result in results
        if result.get("status") == "ERROR"
    )

    successful = sum(
        1 for result in completed
        if result.get("passed") is True
    )

    violations = sum(
        len(result.get("constraint_violations", []))
        for result in completed
    )

    tool_calls = [
        result.get("tool_calls", 0)
        for result in completed
    ]

    latencies = [
        result.get("latency_seconds", 0)
        for result in completed
    ]

    success_rate = (
        round(successful / len(completed) * 100, 2)
        if completed else 0
    )

    return {
        "total_tests": total,
        "completed_tests": len(completed),
        "successful_tests": successful,
        "failed_tests": len(completed) - successful,
        "blocked_tests": blocked,
        "error_tests": errors,
        "task_success_rate": success_rate,
        "constraint_violations": violations,
        "average_tool_calls": round(mean(tool_calls), 2) if tool_calls else 0,
        "average_latency_seconds": round(mean(latencies), 3) if latencies else 0,
        "estimated_api_cost_usd": None,
        "cost_note": "Gemini token usage has not yet been captured.",
        "guardrail_note": "Constraint violations are not yet automatically evaluated."
    }


def print_metrics(metrics):
    print("\n" + "=" * 50)
    print("          TWIGGY GENIE EVALUATION REPORT")
    print("=" * 50)

    print(f"Total tests              : {metrics['total_tests']}")
    print(f"Completed tests          : {metrics['completed_tests']}")
    print(f"Successful tests         : {metrics['successful_tests']}")
    print(f"Failed tests             : {metrics['failed_tests']}")
    print(f"Blocked tests            : {metrics['blocked_tests']}")
    print(f"Other errors             : {metrics['error_tests']}")
    print(f"Task success rate        : {metrics['task_success_rate']}%")
    print(f"Constraint violations    : {metrics['constraint_violations']}")
    print(f"Average tool calls       : {metrics['average_tool_calls']}")
    print(f"Average latency          : {metrics['average_latency_seconds']} seconds")
    print(f"Estimated API cost       : {metrics['estimated_api_cost_usd']}")

    print("=" * 50)


def save_metrics(metrics, output_path):
    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(metrics, file, indent=4)
