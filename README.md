# CyberProbe

CyberProbe is a fast and lightweight web reconnaissance tool designed to discover hidden paths and sensitive endpoints on web servers.

---

## Features

* Fast multi-threaded scanning
* Colored CLI output
* Custom wordlist support
* Optional proxy support
* Retry mechanism
* Save results to file

---

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/CyberProbe.git
cd CyberProbe
pip install -r requirements.txt
```

---

## Usage

### Basic scan

```bash
python3 cyberprobe.py -u example.com
```

### With wordlist

```bash
python3 cyberprobe.py -u example.com -w common_paths.txt
```

### Fast scan (more threads)

```bash
python3 cyberprobe.py -u example.com -t 20
```

### Verbose mode

```bash
python3 cyberprobe.py -u example.com -v
```

### Save results

```bash
python3 cyberprobe.py -u example.com -o results.txt
```

### Without proxy

```bash
python3 cyberprobe.py -u example.com --no-proxy
```

---

## Options

| Argument     | Description           |
| ------------ | --------------------- |
| `-u`         | Target URL (required) |
| `-t`         | Threads (default: 10) |
| `-w`         | Wordlist file         |
| `-v`         | Verbose output        |
| `--no-proxy` | Disable proxies       |
| `-o`         | Output file           |

---

## Wordlist

A small default wordlist is included (`common_paths.txt`).
For better results, use larger wordlists such as SecLists.

---

## Disclaimer

This tool is intended for educational and authorized security testing only.
Do not use it on systems without permission.

---

CyberProbe requires:

- requests -> for sending HTTP requests
- colorama -> for colored terminal output

All other libraries used (argparse, urllib.parse, concurrent.futures, random, os) are built into Python.


## Author

Developed by Abdulrahman Hann
