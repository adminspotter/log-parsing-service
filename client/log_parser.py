"""Log parser for Apache/Nginx combined log format."""
import re

import requests


def parse_log_file(filepath: str) -> list:
    """Parse a log file and return structured log data.

    Returns a list of parsed log entries, each containing:
    ip, timestamp, method, path, status_code, size, referer, user_agent
    """
    pattern = re.compile(
        r'^([0-9.]+) \[([^\]]*)\] "([A-Z]+) ([^"]+)" (\d+) (\d+) "([^"]*)" "([^"]*)"'
    )
    with open(filepath, 'rt') as log_fd:
        result = []
        for line in log_fd.readlines():
            match = pattern.match(line)
            if match:
                result.append(
                    {
                        'ip': match[1],
                        'timestamp': match[2],
                        'method': match[3],
                        'path': match[4].rsplit(' ', 1)[0],
                        'status_code': match[5],
                        'size': match[6],
                        'referer': match[7].strip('-') or None,
                        'user_agent': match[8]
                    }
                )
    return result


def submit_to_service(url: str, data: list) -> bool:
    """Submit parsed log data to the log service."""
    result = requests.post(url, json=data)
    return result.status_code == 200


# Future extensions (not required for take-home)
def watch_directory(path: str, callback) -> None:
    """Watch a directory for new/modified log files."""
    raise NotImplementedError


def run_continuous(directory: str, service_url: str) -> None:
    """Continuously monitor logs and submit to service."""
    raise NotImplementedError

