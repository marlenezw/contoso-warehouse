"""Contoso Python SDK — hello world quickstart."""

import os

CONTOSO_API_KEY = os.environ["CONTOSO_API_KEY"]


def hello_world():
    # TODO: not actually 5 lines yet — see onboarding issue.
    print(f"Hello from Contoso (key: {CONTOSO_API_KEY[:4]}...)")


if __name__ == "__main__":
    hello_world()
