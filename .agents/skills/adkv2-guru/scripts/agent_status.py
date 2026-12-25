"""Summarize one kagent Agent from stdin without echoing arbitrary input fields."""

import json
import sys


ORDER = ("Accepted", "EgressPoliciesApplied", "ResolvedRefs", "Compatible", "Ready")


def summarize(agent):
    if not isinstance(agent, dict) or agent.get("kind") != "Agent":
        raise ValueError("expected one Agent")
    metadata = agent.get("metadata") or {}
    status = agent.get("status") or {}
    if not isinstance(metadata, dict) or not isinstance(status, dict):
        raise ValueError("invalid metadata or status")
    generation = metadata.get("generation")
    conditions = status.get("conditions")
    if conditions is None:
        conditions = []
    if not isinstance(conditions, list):
        raise ValueError("invalid conditions")

    states = {}
    for condition in conditions:
        if not isinstance(condition, dict):
            raise ValueError("invalid condition")
        name = condition.get("type")
        if name not in ORDER:
            continue
        if name in states:
            raise ValueError("duplicate condition")
        value = condition.get("status")
        observed = condition.get("observedGeneration", status.get("observedGeneration"))
        if generation is not None and observed is not None and observed != generation:
            states[name] = "Stale"
        else:
            states[name] = value if value in ("True", "False") else "Unknown"

    ordered = {name: states.get(name, "Missing") for name in ORDER}
    desired = status.get("desiredRevision")
    latest = status.get("latestSuccessfulRevision")
    comparison = "Unavailable"
    if desired and latest:
        comparison = "Match" if desired == latest else "Differ"
    return {
        "conditions": ordered,
        "firstReportedFalse": next((k for k, v in ordered.items() if v == "False"), None),
        "desiredVsLatestSuccessful": comparison,
    }


if __name__ == "__main__":
    try:
        print(json.dumps(summarize(json.load(sys.stdin)), indent=2))
    except ValueError:
        print("Expected one valid Agent JSON object on stdin. Check the input command.", file=sys.stderr)
        sys.exit(2)
