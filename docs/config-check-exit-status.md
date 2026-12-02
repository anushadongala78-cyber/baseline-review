# Reading exit status in automation

Save the JSON report where the reviewer can find it. In a shell without automatic exit on failure, read the status immediately after launching the check.

    python baseline.py examples/policy.json examples/config.json > baseline-report.json
    status=$?
    printf 'Check result: %s\n' "$status"

Exit status 0 means the settings match. Code 1 means the report contains drift. Code 2 means the check could not read a valid input. In PowerShell, read the exit code from $LASTEXITCODE immediately after Python returns. The sample is expected to produce drift.
