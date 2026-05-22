# REFLECTIONS

## Multi-account

To run `costctl` across 100 AWS accounts, I would move from a single default boto3 session to an account/profile loop. Each target account should expose a read/write cross-account IAM role with the minimum permissions needed by each command. The CLI should assume that role per account, collect results into a normalized structure, and print or export an aggregated CSV/JSON report with `account_id`, `account_name`, `region`, `resource_type`, `resource_id`, tags, state, and cost.

## `clean --apply` blast radius

Before allowing `clean --apply` in a shared account, I would want guardrails: mandatory dry-run output, explicit environment/account confirmation, protected tags such as `keep=true`, allowlisted tag prefixes owned by the team, and IAM permissions scoped away from production resources. For larger use, I would also add a second confirmation step showing exact resource IDs and require a change ticket or approval token.

## W7 carry-over

I would keep `list`, `cost`, `tag`, and `migrate-gp3` for W7 because they support discovery, attribution, and low-risk optimization. I would keep `terminate` and `clean` but make them stricter: require account context in the prompt, add more dry-run metadata, and log every destructive action. I would drop any command that cannot show a clear plan before changing infrastructure.
