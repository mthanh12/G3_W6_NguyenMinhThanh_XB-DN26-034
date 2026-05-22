# costctl - G3 XBrain W6 side challenge

`costctl` is a small Python CLI for managing AWS cost-related resources during the XBrain W6 challenge.

## Status

- Group: G3
- Test result: `25/25 passed`
- Verification command: `python -m pytest -q`
- Implemented commands: `list`, `cost`, `terminate`, `tag`, `clean`, `idle`, `migrate-gp3`

## Features

| Command | What it does |
|---------|--------------|
| `list <type>` | List EC2, RDS, S3, or EBS volumes with tag and missing-tag filters |
| `cost --tag k=v --days N` | Query AWS Cost Explorer for tagged cost grouped by service |
| `terminate <type> --id <id>` | Terminate/delete one resource with confirmation by default |
| `tag <type> --id <id> --set k=v` | Add or update tags on one resource |
| `clean --tag k=v` | Dry-run bulk cleanup of tagged EC2 instances and available EBS volumes |
| `clean --tag k=v --apply` | Apply bulk cleanup for matched resources |
| `idle --threshold N --hours H` | Find running EC2 instances with low average CPU |
| `migrate-gp3` | Plan gp2 to gp3 EBS migration and projected savings |
| `migrate-gp3 --apply --volume-id <id>` | Apply gp2 to gp3 migration for one volume |

Resource types: `ec2`, `rds`, `s3`, `volume`.

## Install

```bash
python -m pip install -r requirements-dev.txt
```

## Test

```bash
python -m pytest -q
```

Latest local result:

```text
25 passed
```

## Usage

```bash
python costctl.py --help
python costctl.py list ec2
python costctl.py list ec2 --tag Environment=dev
python costctl.py list ec2 --missing-tag Application
python costctl.py list s3
python costctl.py cost --tag Application=HealthBot --days 7
python costctl.py tag ec2 --id i-0123456789abcdef0 --set Owner=thanh
python costctl.py terminate ec2 --id i-0123456789abcdef0
python costctl.py terminate ec2 --id i-0123456789abcdef0 --force
python costctl.py clean --tag purpose=practice
python costctl.py idle --threshold 5 --hours 24
python costctl.py migrate-gp3
```

## Safety

- `terminate` asks for `y/N` confirmation by default.
- `--force` skips confirmation for CI or scripted use.
- S3 bucket deletion refuses non-empty buckets.
- `clean` is dry-run by default and only mutates resources when `--apply` is passed.
- AWS `ClientError` exceptions are printed as friendly messages instead of tracebacks.

## Sample Output

The original starter example outputs were removed so fake resource IDs are not submitted as real evidence.

Generate fresh output from the AWS workshop account before final submission:

```bash
python costctl.py list ec2 > sample_output/list_ec2_2026-05-22.txt
python costctl.py list ec2 --missing-tag Application > sample_output/list_ec2_missing_app_2026-05-22.txt
python costctl.py cost --tag Application=HealthBot --days 7 > sample_output/cost_HealthBot_2026-05-22.txt
```

If AWS credentials were pasted into chat or another public place, rotate or revoke them before running these commands.

## Submission

Recommended Slack reply format:

```text
G3 — <repo-url> — 25/25 tests passing — implemented: list, cost, terminate, tag, clean, idle, migrate-gp3
```

Create and push the release tag:

```bash
git tag w6-sidechallenge-v1
git push --tags
```

## Team

- Thanh

## License

MIT - see `LICENSE`.
