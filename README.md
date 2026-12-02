# Baseline Review

Compare a synthetic application configuration with explicit security requirements. The CLI reports drift and missing settings while keeping configuration values out of the report.

```sh
python baseline.py examples/policy.json examples/config.json
python -B -m unittest discover -v
```

The demo reports that `audit.enabled` needs review. Exit codes are `0` for a match, `1` for drift, and `2` for an invalid input. Policies are flat JSON objects that map dot-separated setting paths to required JSON values. This is a local policy comparison tool. It neither reads nor changes remote settings.

The repository includes [the expected demo output](examples/expected.json).
