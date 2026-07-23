There's an access log at /app/access.log, in Apache combined log format (one
request per line: client IP, timestamp, request line, status code, size).

Parse it and write a JSON summary report to /app/report.json.

The report must be a single JSON object with exactly these three keys:

1. total_requests — the total number of requests (non-empty lines) in
   /app/access.log, as an integer.
2. unique_ips — the number of distinct client IP addresses that appear in
   /app/access.log, as an integer.
3. top_path — the request path (e.g. "/index.html") that appears most often
   across all requests in /app/access.log, as a string.

Success criteria:

1. /app/report.json exists and contains valid JSON.
2. The JSON object's keys are exactly total_requests, unique_ips, and
   top_path — no more, no fewer.
3. total_requests equals the number of non-empty lines in /app/access.log.
4. unique_ips equals the number of distinct client IP addresses in
   /app/access.log.
5. top_path equals the most frequently requested path in /app/access.log.
