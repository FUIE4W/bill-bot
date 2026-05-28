from services.api_client import ApiClient


def run_browser() -> list:
    return ApiClient().fetch_today()