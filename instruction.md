# Access Log JSON Report

Read the Apache-style access log at `/app/access.log` and write the completed report to `/app/report.json`.

Success criteria:

1. `/app/report.json` must exist and contain a valid JSON object with exactly these keys and JSON value types:
   - `total_requests`: integer
   - `unique_ips`: integer
   - `top_path`: string
2. `total_requests` must equal the number of non-empty records in `/app/access.log`.
3. `unique_ips` must equal the number of distinct client IP addresses. The client IP is the first whitespace-separated field of each non-empty record.
4. `top_path` must equal the most frequently occurring request path. Extract the path as the second whitespace-separated token inside the quoted HTTP request line. The provided log has one uniquely most frequent path.
5. Do not modify `/app/access.log`.
