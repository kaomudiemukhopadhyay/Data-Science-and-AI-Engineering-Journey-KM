"""Report basic Python environment readiness."""

import platform
import sys


def main():
    print("=" * 50)
    print("DATA SCIENCE AND AI ENGINEERING")
    print("Development Environment Check")
    print("=" * 50)

    print(f"Python version: {platform.python_version()}")
    print(f"Python implementation: {platform.python_implementation()}")
    print(f"Operating system: {platform.system()}")

    if sys.prefix != sys.base_prefix:
        print("Virtual environment: Detected")
    else:
        print("Virtual environment: Not detected")

    print("Python execution: Successful")
    print("=" * 50)


if __name__ == "__main__":
    main()
