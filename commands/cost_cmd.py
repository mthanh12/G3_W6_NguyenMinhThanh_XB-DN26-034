"""cost - show cost of resources matching a tag, over the last N days."""
from collections import defaultdict
from datetime import date, timedelta

import boto3

from commands._common import parse_kv


def run(args):
    """Entry point called by costctl.py."""
    key, value = parse_kv(args.tag)
    end = date.today()
    start = end - timedelta(days=args.days)

    ce = boto3.client("ce")
    resp = ce.get_cost_and_usage(
        TimePeriod={"Start": start.isoformat(), "End": end.isoformat()},
        Granularity="DAILY",
        Metrics=["UnblendedCost"],
        Filter={"Tags": {"Key": key, "Values": [value]}},
        GroupBy=[{"Type": "DIMENSION", "Key": "SERVICE"}],
    )

    totals = defaultdict(float)
    for day in resp.get("ResultsByTime", []):
        for group in day.get("Groups", []):
            service = group.get("Keys", ["(unknown)"])[0]
            amount = group.get("Metrics", {}).get("UnblendedCost", {}).get("Amount", "0")
            totals[service] += float(amount)

    title = (
        f"Cost for {key}={value} over last {args.days} days "
        f"({start.isoformat()} -> {end.isoformat()}):"
    )
    print(title)
    print("-" * 60)
    for service, amount in sorted(totals.items(), key=lambda item: item[1], reverse=True):
        print(f"  {service:<45} $ {amount:7.2f}")
    print("-" * 60)
    print(f"  {'TOTAL':<45} $ {sum(totals.values()):7.2f}")
