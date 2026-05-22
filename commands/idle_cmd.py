"""idle - find idle EC2 instances by N-hour CPU average."""
from datetime import datetime, timedelta, timezone
from statistics import mean

import boto3

from commands._common import tags_to_dict


def _avg_cpu(cw, instance_id, hours):
    """Return average CPU percent over the last N hours, or None if no data."""
    end = datetime.now(timezone.utc)
    start = end - timedelta(hours=hours)
    resp = cw.get_metric_statistics(
        Namespace="AWS/EC2",
        MetricName="CPUUtilization",
        Dimensions=[{"Name": "InstanceId", "Value": instance_id}],
        StartTime=start,
        EndTime=end,
        Period=3600,
        Statistics=["Average"],
    )
    datapoints = resp.get("Datapoints", [])
    if not datapoints:
        return None
    return mean(point["Average"] for point in datapoints)


def run(args):
    """Entry point called by costctl.py."""
    ec2 = boto3.client("ec2")
    cw = boto3.client("cloudwatch")
    rows = []
    idle_ids = []

    paginator = ec2.get_paginator("describe_instances")
    for page in paginator.paginate():
        for reservation in page.get("Reservations", []):
            for instance in reservation.get("Instances", []):
                if instance.get("State", {}).get("Name") != "running":
                    continue
                tags = tags_to_dict(instance.get("Tags", []))
                if tags.get("keep", "").lower() == "true":
                    continue
                cpu = _avg_cpu(cw, instance["InstanceId"], args.hours)
                if cpu is not None and cpu < args.threshold:
                    idle_ids.append(instance["InstanceId"])
                rows.append((instance["InstanceId"], instance.get("InstanceType", ""), cpu))

    print(
        f"Scanning running EC2 (excluding keep=true) - threshold "
        f"{args.threshold:.1f}% over {args.hours}h:"
    )
    print("-" * 78)
    for iid, instance_type, cpu in rows:
        if cpu is None:
            print(f"  {iid:<22} {instance_type:<12} cpu_{args.hours}h=NO DATA")
        else:
            marker = "  <- IDLE" if iid in idle_ids else ""
            print(f"  {iid:<22} {instance_type:<12} cpu_{args.hours}h={cpu:5.2f}%{marker}")
    print("-" * 78)
    print()
    print(f"Idle: {len(idle_ids)} instance(s): {idle_ids}")
    print("Tip: combo with terminate ->  ./costctl.py terminate ec2 --id <id>")
