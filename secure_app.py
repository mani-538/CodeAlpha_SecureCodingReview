from pathlib import Path
import os
import ast
import json
import hashlib


# Secure approach 1: Read password from environment variable
APP_PASSWORD_HASH = os.getenv("APP_PASSWORD_HASH", "")


def authenticate(password):
    if not APP_PASSWORD_HASH:
        return False

    password_hash = hashlib.sha256(
        password.encode("utf-8")
    ).hexdigest()

    return password_hash == APP_PASSWORD_HASH


# Secure approach 2: Use safe literal evaluation
def calculate(expression):
    try:
        return ast.literal_eval(expression)
    except (ValueError, SyntaxError):
        return "Invalid expression"


# Secure approach 3: Avoid shell command execution

def generate_report(filename):

    report_directory = Path(__file__).parent / "reports"
    report_directory.mkdir(exist_ok=True)

    allowed_directory = report_directory.resolve()
    requested_file = (allowed_directory / filename).resolve()

    # Prevent access outside the reports directory
    if not requested_file.is_relative_to(allowed_directory):
        return "Access denied"

    if not requested_file.is_file():
        return "File not found"

    try:
        with open(requested_file, "r", encoding="utf-8") as file:
            return file.read()
    except OSError:
        return "Unable to read file"



# Secure approach 4: Use JSON instead of pickle
def load_user_data(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError):
        return None


if __name__ == "__main__":
    print("Secure User Management Application")
    print("Security improvements implemented.")
