import requests as req
import argparse
import json

# ANSI color codes
GREEN = '\033[92m'
RED = '\033[91m'
RESET = '\033[0m'
BOLD = '\033[1m'
CYAN = '\033[96m'

def get_endpoints(file):
  try:
    with open(file, "r") as file:
      data = json.load(file)
      return data
  except FileNotFoundError:
    print(f"{RED}The file '{file}' was not found.{RESET}")
    return []
  except json.JSONDecodeError:
    print(f"{RED}'{file}' is not a valid JSON file.{RESET}")
    return []
  
parser = argparse.ArgumentParser(description="Automated API Health Check Tool")
parser.add_argument('-u', '--url', type=str, required=False, help="Base URL prefix for all endpoints")
parser.add_argument("-f", "--file", type=str, required=False, help="Path to the JSON config file")
parser.add_argument('-t', '--timeout', type=int, default=5, help="Timeout for each request in seconds (default: 5)")
parser.add_argument('-v', '--verbose', action='store_true', required=False, help="Enable verbose")
parser.add_argument('-o', '--output', action='store_true', required=False, help="Show output")

args = parser.parse_args()
file, timeout, url = args.file, args.timeout, args.url
verbose, output = args.verbose, args.output
count, ping, good = 0, 0, 0

if url is None:
  print(f"{RED}Target URL is required")
  exit()
elif file is None:
  print(f"{RED}Endpoints file is required")
  exit()

def check_endpoint(endpoints, timeout=5):
  global count, ping, good
  print(f"\n{RESET}Starting API health check...{RESET}\n")
  
  for endpoint in endpoints:
    api = endpoint.get("endpoint")
    method = endpoint.get('method', "GET")
    if verbose:
      print(f"{CYAN}>> Pinging {BOLD}[{method}] {url}{api}{RESET}")
    try:
      resp = req.request(method, f"{url}{api}", timeout=timeout)
      count += 1
      extra_info = f" - {BOLD}{method} - {url}{api}{RESET}"
      if resp.status_code in [200, 201, 204]:
        ping += 1
        good += 1
        print(f"[{GREEN}{resp.status_code} OK{RESET}]{extra_info if not verbose else ''}")
        if output: print(f"{BOLD:>7}↳ {resp.text[0:150]}{"..." if len(resp.text) > 150 else ""}{RESET}\n")
      else:
        ping += 1
        print(f"[{RED}{resp.status_code} ERROR{RESET}]{extra_info if not verbose else ''}")
        if output: print(f"{BOLD:>7}↳ {resp.text[0:150]}{"..." if len(resp.text) > 150 else ""}{RESET}\n")
    
    except req.exceptions.RequestException as e:
      print(f"Can't connect to the server {RED}[ OFFLINE ]{RESET}...")
      if verbose:
        print(f"{RED:>7}↳ {e}{RESET}\n")
      print("Exiting Program...")
      exit()

endpoints = get_endpoints(file)
check_endpoint(endpoints)

print(f"{BOLD}{GREEN}{'\n' if not output else ''}{'Total Endpoints'.ljust(16, ' ')}: {count}")
print(f"{'Good Endpoints'.ljust(16, ' ')}: {good} ({(good/count)*100}%)")
