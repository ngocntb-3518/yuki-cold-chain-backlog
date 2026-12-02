"""Thin wrapper over the GitHub CLI: REST + GraphQL calls with throttling and retry. Standard library only."""
import json
import subprocess
import time

THROTTLE_SECONDS = 1.3  # stay well under GitHub's content-creation secondary rate limit


class GhError(RuntimeError):
    pass


def _run(args, stdin=None):
    proc = subprocess.run(["gh"] + args, input=stdin, capture_output=True, text=True, encoding="utf-8")
    return proc.returncode, proc.stdout, proc.stderr


def call(args, stdin=None, retries=4, retry_server_errors=True):
    """Run gh; retry on rate limits (and on 5xx when it is safe to repeat the request). Returns stdout text."""
    for attempt in range(retries + 1):
        code, out, err = _run(args, stdin)
        if code == 0:
            return out
        text = (err + out).lower()
        limited = "rate limit" in text or "abuse" in text or "retry-after" in text
        server = retry_server_errors and ("502" in text or "503" in text or "504" in text)
        if attempt < retries and (limited or server):
            time.sleep(60 * (attempt + 1))
            continue
        raise GhError("gh %s -> %s" % (" ".join(args[:3]), (err or out).strip()[:400]))


def rest(method, path, body=None, throttle=False):
    """REST call returning parsed JSON ({} for empty responses)."""
    args = ["api", "-X", method, path]
    stdin = None
    if body is not None:
        args += ["--input", "-"]
        stdin = json.dumps(body)
    # a server error on a write may still have created the object: never blindly repeat it
    out = call(args, stdin, retry_server_errors=(method == "GET"))
    if throttle:
        time.sleep(throttle if throttle is not True else THROTTLE_SECONDS)
    return json.loads(out) if out.strip() else {}


def graphql(query, **variables):
    args = ["api", "graphql", "-f", "query=" + query]
    for key, value in variables.items():
        flag = "-F" if isinstance(value, (int, bool)) else "-f"
        args += [flag, "%s=%s" % (key, value)]
    return json.loads(call(args))
