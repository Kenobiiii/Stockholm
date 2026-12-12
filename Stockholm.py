import argparse
import os
import sys
from pathlib import Path
from cryptography.fernet import Fernet

silence = False

def print_error(error_msg: str, exit_code: int = 1):
    print(f"❌ {error_msg}", file=sys.stderr)
    sys.exit(exit_code)

def print_success(success_msg: str):
    print(f"✅ {success_msg}")

def print_alert(alert_msg: str):
    print(f"⚠️  {alert_msg}", file=sys.stderr)

def encripter():
    home_path = Path.home() / "infection"
    for file in home_path.iterdir():
        if file.is_file():
            if not silence:
                print(f" path {file}")


def main():
    global silence
    parser = argparse.ArgumentParser(description="Basic ransomware EDUCATIONAL project")
    parser.add_argument('-o', '-override', action='store_true', help="Override the safety check of enviroment")
    parser.add_argument('-v', '-version', action='version', version='%(prog)s 0.1')
    parser.add_argument('-r', '-reverse', nargs=1, help='Key for decrypt')
    parser.add_argument('-s', '-silence', action='store_true' ,help="Silence the files encrypted during the process")
    args = parser.parse_args()

    silence = args.s
    if args.o == False:
        print_alert("Are you sure you are in a safe enviroment? [y,N]")
        try:
            answer = "N"
            answer = input("> ")
        except EOFError:
            print(file=sys.stderr)
            print_error("Operation cancelled with CTRL-D")
        if not answer.lower().strip() == "y":
            print_error("Use a VM!!!")
    if not args.r:
        print("asd")
    else:
        encripter()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(file=sys.stderr)
        print_error("Interrupted with CTRL-C", 130)

