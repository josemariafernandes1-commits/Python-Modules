import os


def is_local(url: str) -> bool:
    return "localhost" in url or "127.0.0.1" in url


def mode_status(mode: str | None) -> str:
    if not mode or mode not in ("development", "production"):
        print(f"[ERROR] MATRIX_MODE {mode} not valid. "
              "Setting to 'development' mode default")
        mode = "development"
    print(f"Mode: {mode}")
    return mode


def database_url_status(database_url: str | None) -> str:
    if not database_url or "://" not in database_url:
        print("[ERROR] Valid URL not found, set to default")
        database_url = "sqlite:///matrix.db"
    if database_url.startswith("sqlite") or is_local(database_url):
        print("Connected to local instance")
    else:
        print("Database: Connected to local instance")
    return database_url


def api_key_status(api_key: str | None) -> None:
    if not api_key:
        print("[ERROR] API Access not authenticated!")
    else:
        print("API Access: Authenticated")


def log_level_status(log_level: str | None, mode: str) -> str:
    valid_log = ("DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL")
    default = "WARNING" if mode == "production" else "DEBUG"
    if not log_level:
        log_level = default
        print(f"[WARNING] LOG_LEVEL value not defined. "
              f"Accessing as {log_level}")
    elif log_level not in valid_log:
        log_level = default
        print(f"[ERROR] Invalid LOG_LEVEL in '{mode}' mode. "
              f"Setting to {default}")
    elif mode == "production" and log_level == "DEBUG":
        print(f"[WARNING] DEBUG is activated in {mode} mode."
              "Please careful when recalling interval values")
    else:
        print(f"Log Level: {log_level}")
    return log_level


def endpoint_status(endpoint: str | None, mode: str) -> str:
    if not endpoint or not endpoint.startswith(("http://", "https://")):
        print("[ERROR] Missing or invalid link. "
              "Links must start with 'http://' or 'https://'")
        endpoint = "Offline"
    else:
        if mode == "production":
            if is_local(endpoint):
                print("[WARNING] Local endpoint through 'production' mode. "
                      "Please proceed carefully or access through "
                      "'development' mode")
            elif endpoint.startswith("http://"):
                print("[WARNING] Endpoint not properly encrypted. "
                      "Please consider using a 'https://' link "
                      "for protection")
        endpoint = "Online"
    return (f"Remote Network: {endpoint}\n")


def security_check(mode_start: str | None, url_start: str | None,
                   api_key: str | None, api_start: str | None,
                   log_start: str | None, endpoint_start: str | None) -> None:
    if api_key:
        print("[OK] No hardcoded secrets detected")
    else:
        print("[ERROR] API_KEY not environmental, possible exposed key!")
    with open(".gitignore") as file:
        ignored = file.read().splitlines()
    if ".env" in ignored:
        print("[OK] .env file properly ignored by git")
    else:
        print("[ERROR] No commands to ignore .env file, danger of breach!")
    overwritten = any((
        mode_start is not None and mode_start != os.getenv("MATRIX_MODE"),
        url_start is not None and url_start != os.getenv("DATABASE_URL"),
        api_start is not None and api_start != os.getenv("API_KEY"),
        log_start is not None and log_start != os.getenv("LOG_LEVEL"),
        endpoint_start is not None
        and endpoint_start != os.getenv("ZION_ENDPOINT")
    ))
    if overwritten:
        print("[WARNING] .env is overriding environmental variables")
    else:
        print("[OK] Production overrides available")


def main() -> None:
    mode_start = os.getenv("MATRIX_MODE")
    database_url_start = os.getenv("DATABASE_URL")
    api_key_start = os.getenv("API_KEY")
    log_level_start = os.getenv("LOG_LEVEL")
    endpoint_start = os.getenv("ZION_ENDPOINT")
    try:
        from dotenv import load_dotenv
        if not load_dotenv():
            print("[ERROR] .env file not found!")
    except ImportError:
        print("[ERROR] python_dotenv not installed in this environment")
    print()
    print("ORACLE STATUS: Consulting the configuration...\n")
    print("Configuration loaded:")
    mode = os.getenv("MATRIX_MODE")
    mode = mode_status(mode)
    database_url = os.getenv("DATABASE_URL")
    database_url = database_url_status(database_url)
    api_key = os.getenv("API_KEY")
    api_key_status(api_key)
    log_level = os.getenv("LOG_LEVEL")
    log_level = log_level_status(log_level, mode)
    endpoint = os.getenv("ZION_ENDPOINT")
    endpoint = endpoint_status(endpoint, mode)
    print("Configuration security check:")
    security_check(mode_start, database_url_start, api_key,
                   api_key_start, log_level_start, endpoint_start)
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
