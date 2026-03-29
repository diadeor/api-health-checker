# API Health Monitor CLI

A lightweight, command-line utility built in pure Python to automate the testing and monitoring of RESTful API endpoints. 

Designed to replace manual API clicking, this tool allows developers to quickly batch-ping multiple routes across different HTTP methods (GET, POST, PUT, DELETE) using a simple, array-based JSON configuration file. It features customizable timeout limits, robust error handling for offline servers, and configurable terminal outputs.

## Key Features
* **Dynamic Routing:** Reads endpoints and HTTP verbs directly from a localized JSON array.
* **Smart Error Handling:** Catches socket timeouts, DNS failures, and offline servers without crashing the script.
* **Custom CLI Flags:** Built with `argparse` for a native terminal experience, including verbose debugging and output formatting.
* **Colorized Console:** Utilizes ANSI escape codes for highly readable, scannable terminal output.

## Installation & Setup

**1. Clone the repository**
```bash
git clone https://github.com/diadeor/api-health-checker.git
cd api-health-checker
```

**2. Setup Virtual Environment**
```bash
python -m venv venv
source venv/bin/activate
```

**3. Install Dependencies**
```bash
pip install requests
```

## Configuration

This tool requires a json configuration file containing an array of objects. Each object must define the target `endpoint` and the HTTP `method`.

Create an `endpoints.json` file in the root directory formatted exactly like this:
```json
[
  {
    "endpoint": "/api/users",
    "method": "GET"
  },
  {
    "endpoint": "/api/auth/sign-in",
    "method": "POST"
  },
  {
    "endpoint": "/api/products",
    "method": "GET"
  }
]
```

## Usage & CLI Flags

Run the script from your terminal. By default, it will look for a file named `endpoints.json` in the current directory and use a 5-second timeout.

```zsh
# Run with default settings
python health_checker.py
```

#### Available Commands Line Arguments:
| Flag | Long Name | Description                                     |
| :--- | :-------- | :---------------------------------------------- |
| -u   | --url     | Target URL                                      |
| -f   | --file    | Path to the JSON config<br>file                 |
| -t   | --timeout | Timeout in seconds                              |
| -v   | --verbose | Enable verbosity to see<br>detailed information |
| -o   | --output  | Show output returned by<br>the endpoints        |
| -h   | --help    | Show help                                       |

#### Usage
```zsh
python health_checker.py -u dummyjson.com -f endpoints.json

python health_checker.py -u https://localhost:5000 -f endpoints.json -v -o

python health_checker.py -h
```
