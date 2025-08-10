from collections import defaultdict

def average(logs):
    report = defaultdict(lambda: [0, 0.0])

    for log in logs:
        report[log['url']][0] += 1
        report[log['url']][1] += log['response_time']

    report = [
        {'handler': handler, 'total': values[0],
         'avg_response_time': round(values[1] / values[0], 3)}
        for handler, values in report.items()
    ]
    report.sort(key=lambda x: x['total'], reverse=True)
    return report
