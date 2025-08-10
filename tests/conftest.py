from datetime import datetime

import pytest

@pytest.fixture()
def set_args(monkeypatch):
    monkeypatch.setattr("sys.argv",
                        ['', '--file', 'example1.log', 'example2.log', '--report', 'average', '--date', '2025-22-06'])

@pytest.fixture()
def get_logs():
    return [{"@timestamp": "2025-06-24T13:57:32+00:00", "status": 200, "url": "/api/context/", "request_method": "GET", "response_time": 0.15, "http_user_agent": "..."},
        {"@timestamp": "2025-07-22T13:57:32+00:00", "status": 200, "url": "/api/context/", "request_method": "GET", "response_time": 0.05, "http_user_agent": "..."},
        {"@timestamp": "2024-06-22T13:57:32+00:00", "status": 200, "url": "/api/homeworks/", "request_method": "GET", "response_time": 0.05, "http_user_agent": "..."},
        {"@timestamp": "2025-06-22T13:57:32+00:00", "status": 200, "url": "/api/homeworks/", "request_method": "GET", "response_time": 0.07, "http_user_agent": "..."},
        {"@timestamp": "2025-06-22T13:57:32+00:00", "status": 200, "url": "/api/users/", "request_method": "GET", "response_time": 0.35, "http_user_agent": "..."}]

@pytest.fixture()
def get_date():
    return datetime.strptime('2025-22-06', '%Y-%d-%m').date()
