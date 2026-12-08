"""
Log File Parser & Error Monitor
Author: Student F
Date: 2026-05-05
"""

import re
from collections import Counter, defaultdict
from pathlib import Path

class LogMonitor:
    LOG_PATTERN = re.compile(
        r'(?P<timestamp>\d{4}-\d{2}-\d{2}\s\d{2}:\d{2}:\d{2})\s'
        r'(?P<level>INFO|WARN|ERROR|DEBUG)\s'
        r'\[(?P<module>[^\]]+)\]\s'
        r'(?P<message>.*)'
    )

    def __init__(self, log_file_path):
        self.log_path = Path(log_file_path)
        self.parsed_entries = []
        self.error_count = 0
        self.warning_count = 0

    def parse_file(self):
        if not self.log_path.exists():
            raise FileNotFoundError(f"Log file not found: {self.log_path}")

        with open(self.log_path, 'r', encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                if not line:
                    continue

                match = self.LOG_PATTERN.match(line)
                if match:
                    entry = match.groupdict()
                    entry['line_number'] = line_num
                    self.parsed_entries.append(entry)

                    if entry['level'] == 'ERROR':
                        self.error_count += 1
                    elif entry['level'] == 'WARN':
                        self.warning_count += 1
                else:
                    self.parsed_entries.append({
                        'raw': line,
                        'line_number': line_num,
                        'parsed': False
                    })

    def get_level_distribution(self):
        levels = [e['level'] for e in self.parsed_entries if e.get('parsed', True)]
        return dict(Counter(levels))

    def get_errors_by_module(self):
        errors = defaultdict(list)
        for entry in self.parsed_entries:
            if entry.get('level') == 'ERROR':
                errors[entry['module']].append({
                    'timestamp': entry['timestamp'],
                    'message': entry['message'],
                    'line': entry['line_number']
                })
        return dict(errors)

    def find_error_patterns(self, min_occurrences=3):
        error_messages = [
            e['message'] for e in self.parsed_entries 
            if e.get('level') == 'ERROR'
        ]

        # Extract common error patterns (simplified)
        patterns = Counter()
        for msg in error_messages:
            # Normalize by removing specific values
            pattern = re.sub(r"'[^']*'|\d+", "<VALUE>", msg)
            patterns[pattern] += 1

        return {k: v for k, v in patterns.items() if v >= min_occurrences}

    def generate_alert_report(self, threshold=10):
        distribution = self.get_level_distribution()
        errors_by_module = self.get_errors_by_module()
        patterns = self.find_error_patterns()

        alert_level = "NORMAL"
        if self.error_count >= threshold:
            alert_level = "CRITICAL"
        elif self.error_count >= threshold // 2:
            alert_level = "WARNING"

        report = f"\n{'='*60}\n"
        report += f"LOG MONITORING REPORT\n"
        report += f"{'='*60}\n"
        report += f"Source: {self.log_path}\n"
        report += f"Total Entries: {len(self.parsed_entries)}\n"
        report += f"Alert Level: {alert_level}\n"
        report += f"{'-'*60}\n"

        report += "\nLevel Distribution:\n"
        for level, count in sorted(distribution.items()):
            bar = "█" * (count // max(1, len(self.parsed_entries) // 50))
            report += f"  {level:8s}: {count:4d} {bar}\n"

        if errors_by_module:
            report += "\nErrors by Module:\n"
            for module, errs in errors_by_module.items():
                report += f"  {module}: {len(errs)} errors\n"

        if patterns:
            report += "\nRecurring Error Patterns:\n"
            for pattern, count in patterns.items():
                report += f"  ({count}x) {pattern}\n"

        report += f"{'='*60}\n"
        return report


def main():
    # Create a sample log file for demonstration
    sample_log = """2026-05-01 09:15:32 INFO [auth] User login successful: user123
2026-05-01 09:16:45 WARN [database] Connection pool nearing limit: 45/50
2026-05-01 09:17:12 ERROR [api] Failed to process request: 'invalid_payload'
2026-05-01 09:18:03 ERROR [api] Failed to process request: 'missing_field'
2026-05-01 09:19:27 INFO [cache] Cache miss for key 'user_profile_123'
2026-05-01 09:20:15 ERROR [database] Query timeout after 30000ms
2026-05-01 09:21:44 DEBUG [api] Request payload: {'id': 456}
2026-05-01 09:22:01 ERROR [api] Failed to process request: 'rate_limited'
2026-05-01 09:23:19 WARN [memory] Heap usage at 82%
2026-05-01 09:24:33 ERROR [database] Query timeout after 30000ms"""

    # Write sample log
    log_path = Path("/tmp/sample_app.log")
    log_path.write_text(sample_log)

    monitor = LogMonitor(str(log_path))
    monitor.parse_file()
    print(monitor.generate_alert_report())


if __name__ == "__main__":
    main()
