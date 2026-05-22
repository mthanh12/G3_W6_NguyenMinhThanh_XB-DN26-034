# sample_output

This folder is reserved for real `costctl` output from the AWS workshop account.

The starter example files were removed so fabricated resource IDs are not submitted as real evidence.

Generate fresh files before final submission if AWS access is available:

```bash
python costctl.py list ec2 > sample_output/list_ec2_2026-05-22.txt
python costctl.py list ec2 --missing-tag Application > sample_output/list_ec2_missing_app_2026-05-22.txt
python costctl.py cost --tag Application=HealthBot --days 7 > sample_output/cost_HealthBot_2026-05-22.txt
```

Rotate or revoke any credentials that were exposed before running commands against AWS.
