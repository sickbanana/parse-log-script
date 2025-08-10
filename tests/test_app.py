from ..src.main import parse_args, date_filter, parse_json_log
from ..src.reports import average


def test_parse_args(set_args, get_date):
    args = parse_args()
    assert args.file == ['example1.log', 'example2.log']
    assert args.report == 'average'
    assert args.date == get_date

def test_parse_json(get_logs):
    logs = parse_json_log(['data/my_example1.log'])
    assert logs == get_logs

def test_date_filter(get_logs, get_date):
    logs = date_filter(get_logs, get_date)
    assert len(logs) == 2

def test_average_report(get_logs):
    report = average(get_logs)
    assert report[0]['avg_response_time'] == 0.1
    assert report[1]['avg_response_time'] == 0.06
    assert report[2]['avg_response_time'] == 0.35
