import requests
import argparse
import sys

parser = argparse.ArgumentParser()
parser.add_argument('-w', '--wordlist', type=str, required=True, help="Path to wordlist file")
parser.add_argument('-u', '--url', type=str, required=True, help="Target URL")
args = parser.parse_args()

print("Target url:", args.url, "\n")

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

try:
    with open(args.wordlist, 'r', encoding='utf-8', errors='ignore') as f:
        lines = [l.strip() for l in f if l.strip()]
except Exception as e:
    print("[-] Could not open wordlist:", e)
    sys.exit(1)

# Basic URL check
if not (args.url.startswith('http://') or args.url.startswith('https://')):
    print("[-] Please enter a valid URL with schema (http/https)")
    sys.exit(1)

for entry in lines:
    # avoid double slashes
    target = args.url.rstrip('/') + '/' + entry.lstrip('/')
    try:
        r = requests.get(target, headers=headers, timeout=6, allow_redirects=True)
        # 404 means page not found
        if r.status_code != 404:
            print(f"[+] {target} : {r.status_code}")
    except requests.exceptions.RequestException as e:
        print("[-] Request error for", target, ":", e)
