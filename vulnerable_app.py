
import subprocess
import pickle


# VULNERABILITY 1: Hardcoded password
APP_PASSWORD = "admin123"


def authenticate(password):
    return password == APP_PASSWORD


# VULNERABILITY 2: Unsafe eval()
def calculate(expression):
    return eval(expression)


# VULNERABILITY 3: Command execution with shell=True
def generate_report(filename):
    subprocess.run(
        f"type {filename}",
        shell=True,
        check=False
    )


# VULNERABILITY 4: Unsafe deserialization
def load_user_data(filename):
    with open(filename, "rb") as file:
        return pickle.load(file)


if __name__ == "__main__":
    print("Sample User Management Application")
    print("Created for Secure Coding Review")
