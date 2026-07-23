Analyze the Apache-style access log located at /app/access.log and create a JSON summary report at /app/report.json.

Success criteria:

1. The output must be valid JSON and contain exactly these three keys: "total_requests", "unique_ips", and "top_path".
2. "total_requests" must be the number of non-empty request lines in /app/access.log.
3. "unique_ips" must be the number of distinct client IP addresses in /app/access.log.
4. "top_path" must be the most frequently requested URL path in /app/access.log.