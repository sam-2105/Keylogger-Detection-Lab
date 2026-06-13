import os
import re
import hashlib

SAMPLE_FILE = "sample/keylogger.py"

KEYWORDS = [
    "pynput",
    "keyboard.Listener",
    "on_press",
    "on_release",
    "generate_text_log",
    "generate_json_file",
]

def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as f:
        while chunk := f.read(4096):
            sha256.update(chunk)

    return sha256.hexdigest()


def extract_indicators(content):
    findings = []

    for keyword in KEYWORDS:
        if keyword in content:
            findings.append(keyword)

    return findings


def main():
    print("=" * 50)
    print("Python Keylogger Analysis Tool")
    print("=" * 50)

    if not os.path.exists(SAMPLE_FILE):
        print(f"Sample not found: {SAMPLE_FILE}")
        return

    with open(SAMPLE_FILE, "r", encoding="utf-8") as file:
        content = file.read()

    file_hash = calculate_hash(SAMPLE_FILE)

    print(f"\nSample: {SAMPLE_FILE}")
    print(f"SHA256: {file_hash}")

    findings = extract_indicators(content)

    print("\nIndicators Found:")
    if findings:
        for item in findings:
            print(f" [+] {item}")
    else:
        print(" No indicators found.")

    print("\nRisk Assessment:")
    if len(findings) >= 4:
        print(" HIGH")
    elif len(findings) >= 2:
        print(" MEDIUM")
    else:
        print(" LOW")

    print("\nAnalysis Complete")


if __name__ == "__main__":
    main()