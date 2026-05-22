import requests
import argparse
from concurrent.futures import ThreadPoolExecutor

# basic settings
TIMEOUT = 3
VALID_CODES = [200, 301, 302, 403]


def make_request(base_url, endpoint):
    url = base_url.rstrip("/") + "/" + endpoint.strip()

    try:
        res = requests.get(
            url,
            timeout=TIMEOUT,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        if res.status_code in VALID_CODES:
            print(f"[{res.status_code}] {url}")

    except requests.exceptions.RequestException:
        # ignore failed requests (timeouts, connection errors, etc.)
        pass


def run_scan(target, wordlist, threads):
    print(f"\nTarget: {target}")
    print(f"Wordlist: {wordlist}")
    print(f"Threads: {threads}\n")

    try:
        with open(wordlist, "r") as f:
            entries = f.readlines()
    except FileNotFoundError:
        print("Wordlist not found.")
        return

    with ThreadPoolExecutor(max_workers=threads) as pool:
        for entry in entries:
            pool.submit(make_request, target, entry)

    print("\nDone.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-u", "--url", required=True, help="Target URL")
    parser.add_argument("-w", "--wordlist", required=True, help="Wordlist file")
    parser.add_argument("-t", "--threads", type=int, default=10, help="Number of threads")

    args = parser.parse_args()

    run_scan(args.url, args.wordlist, args.threads)


if __name__ == "__main__":
    main()