import json
import argparse
from datetime import datetime

from tabulate import tabulate
from . import reports

def parse_args():
    parser = argparse.ArgumentParser(description='My example explanation')
    parser.add_argument('--file', nargs='*', required=True, help='путь к файлу с логами')
    parser.add_argument('--report', required=True, help='название составляемого отчета')
    parser.add_argument('--date', type=lambda s: datetime.strptime(s, '%Y-%d-%m').date(), help='фильтрация по дате')
    return parser.parse_args()


def parse_json_log(file_paths):
    logs = []

    for file_path in file_paths:
        with open(file_path, 'r', encoding='utf-8') as file:
            for line in file:
                data = json.loads(line)
                logs.append(data)

    return logs


def date_filter(logs, date):
    return list(filter(lambda x: datetime.fromisoformat(x['@timestamp']).date() == date, logs))


if __name__ == '__main__':
    args = parse_args()
    logs = parse_json_log(args.file)
    if args.date:
        logs = date_filter(logs, args.date)
    f = getattr(reports, args.report)
    report = f(logs)
    print(tabulate(report, headers = "keys", showindex="always"))
