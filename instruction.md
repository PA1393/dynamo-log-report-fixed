An Apache-style access log is available at `/app/access.log`. Parse it and
write a JSON summary report to `/app/report.json`.

The report must be a single JSON object with exactly these keys:

- `total_requests` (integer) — the number of non-empty request lines in the log.
- `unique_ips` (integer) — the number of distinct client IP addresses (the
  first whitespace-separated field of each line).
- `top_path` (string) — the request path that appears in the most requests
  (the token immediately following the HTTP method inside the quoted
  request string, e.g. `/index.html` in `"GET /index.html HTTP/1.1"`).

## Success criteria

1. `/app/report.json` exists and is a JSON object whose keys are exactly
   `total_requests`, `unique_ips`, and `top_path`, with types integer,
   integer, and string respectively.
2. `total_requests` equals `6`.
3. `unique_ips` equals `3`.
4. `top_path` equals `"/index.html"`.
