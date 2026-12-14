# nizet usage

Lint-style b64url pad checks for JSON Web Tokens, implemented in Python with zero dependencies.

```sh
python -m nizet sample.jwt
```

From code:

```python
from main import run

code = run(["--json", "sample.jwt"])
raise SystemExit(code)
```

Returns 0 if nothing was found, 1 if any check failed, 2 if the input could not be read.

## Command-line options

| Option | Effect |
|---|---|
| `--apply` | write fixes to a new file |
| `--no-output` | only the exit status matters |
| `--first N` | check only the first N tokens |
| `--stop` | halt after the first failing check |
