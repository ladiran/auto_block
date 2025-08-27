import requests

BLACKLIST_URL = "https://raw.githubusercontent.com/dmachard/blocklist-domains/data/blocklist.txt"

def get_blacklist_domains(limit=None):
    """
    Fetches the blacklist domains from the given URL.
    An optional limit can be provided for testing.
    """
    try:
        response = requests.get(BLACKLIST_URL)
        response.raise_for_status()  # Raise an exception for bad status codes
        domains = response.text.strip().split("\n")
        if limit:
            return domains[:limit]
        return domains
    except requests.exceptions.RequestException as e:
        print(f"Error fetching domain blacklist: {e}")
        return []

if __name__ == "__main__":
    domains = get_blacklist_domains()
    if domains:
        print(f"Successfully fetched {len(domains)} domains.")
    else:
        print("Failed to fetch domains.")
