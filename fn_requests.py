import requests
def use_requests():
    try: return f'Requests: Статус запиту до GitHub API -> {requests.get("https://github.com", timeout=5).status_code}'
    except: return 'Requests: Помилка з\'єднання'