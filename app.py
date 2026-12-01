import os
import platform
from datetime import datetime


def main():
    app_name = os.getenv("APP_NAME", "Python Docker App")
    print("=" * 45)
    print(f"Welcome to {app_name}!")
    print(f"Current Time (UTC): {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"OS: {platform.system()} ({platform.release()})")
    print(f"Python Version: {platform.python_version()}")
    print("=" * 45)


if __name__ == "__main__":
    main()