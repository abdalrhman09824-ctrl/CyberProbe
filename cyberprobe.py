import requests
import argparse
from urllib.parse import urlparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import random
import os
from colorama import Fore, Style, init

init(autoreset=True)

# ===============================
# Banner
# ===============================
def banner():
    print(Fore.MAGENTA + "┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓")
    print(Fore.CYAN + "┃        CYBERPROBE            ┃")
    print(Fore.MAGENTA + "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛")

    print(Fore.YELLOW + "WebRecon Pro v5.0 | Advanced Scanner 🚀\n")


# ===============================
# User Agents
# ===============================
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
    "Mozilla/5.0 (X11; Linux x86_64)",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 14_0 like Mac OS X)"
]


# ===============================
# Validate Target
# ===============================
def validate_target(target):
    if not target.startswith("http"):
        target = "http://" + target

    parsed = urlparse(target)

    if not parsed.netloc or "." not in parsed.netloc:
        return None

    return target.rstrip("/")


# ===============================
# Load Wordlist
# ===============================
def load_wordlist(path):
    if not os.path.exists(path):
        print(Fore.RED + "[-] Wordlist not found!")
        return None

    with open(path, "r") as f:
        words = [w.strip() for w in f if w.strip()]

    if not words:
        print(Fore.RED + "[-] Wordlist is empty!")
        return None

    return words


# ===============================
# Fetch Proxies
# ===============================
def fetch_proxies():
    urls = [
        "https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt",
        "https://raw.githubusercontent.com/ShiftyTR/Proxy-List/master/http.txt"
    ]

    proxies = []

    for url in urls:
        try:
            res = requests.get(url, timeout=5)
            res.raise_for_status()

            proxies += ["http://" + p for p in res.text.splitlines() if p.strip()]

        except requests.RequestException:
            continue

    print(Fore.GREEN + f"[+] Loaded {len(proxies)} proxies")
    return proxies


# ===============================
# Scan Function
# ===============================
def scan(target, path, proxies, verbose):
    url = f"{target}/{path}"

    headers = {
        "User-Agent": random.choice(USER_AGENTS)
    }

    for _ in range(3):
        proxy = None

        if proxies:
            p = random.choice(proxies)
            proxy = {"http": p, "https": p}

        try:
            r = requests.get(url, headers=headers, proxies=proxy, timeout=5)
            code = r.status_code

            if code in [200, 301, 302, 403, 401]:
                print(Fore.GREEN + f"[FOUND] {url} [{code}]")
                return (url, code)

            elif verbose:
                print(Fore.BLUE + f"[{code}] {url}")

        except requests.RequestException:
            continue

    if verbose:
        print(Fore.RED + f"[ERR] {url}")

    return None


# ===============================
# Save Results
# ===============================
def save_results(results, filename="results.txt"):
    with open(filename, "w") as f:
        for url, code in results:
            f.write(f"{url} ({code})\n")

    print(Fore.YELLOW + f"\n[+] Results saved to {filename}")


# ===============================
# Main
# ===============================
def main():
    banner()

    parser = argparse.ArgumentParser(description="WebRecon Pro Scanner")

    parser.add_argument("-u", "--url", help="Target URL", required=True)
    parser.add_argument("-t", "--threads", type=int, default=10)
    parser.add_argument("-w", "--wordlist", help="Wordlist file")
    parser.add_argument("-v", "--verbose", action="store_true")
    parser.add_argument("--no-proxy", action="store_true")
    parser.add_argument("-o", "--output", help="Output file")

    args = parser.parse_args()

    target = validate_target(args.url)
    if not target:
        print(Fore.RED + "[-] Invalid target!")
        return

    if args.wordlist:
        wordlist = load_wordlist(args.wordlist)
        if not wordlist:
            return
    else:
        print(Fore.YELLOW + "[!] Using default wordlist")
        wordlist = ["admin", "login", "dashboard", "uploads", "config"]

    proxies = [] if args.no_proxy else fetch_proxies()

    print(Fore.CYAN + f"\n[+] Target: {target}")
    print(Fore.CYAN + f"[+] Threads: {args.threads}")
    print(Fore.CYAN + f"[+] Paths: {len(wordlist)}\n")

    results = []

    with ThreadPoolExecutor(max_workers=args.threads) as executor:
        futures = [
            executor.submit(scan, target, path, proxies, args.verbose)
            for path in wordlist
        ]

        for future in as_completed(futures):
            res = future.result()
            if res:
                results.append(res)

    print(Fore.MAGENTA + "\n=== Scan Results ===")

    if results:
        for url, code in results:
            print(Fore.GREEN + f"{url} ({code})")
    else:
        print(Fore.RED + "No results found")

    if args.output:
        save_results(results, args.output)

    print(Fore.YELLOW + "\n[+] Scan Completed!")


if __name__ == "__main__":
    main()
