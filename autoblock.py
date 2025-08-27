import argparse
import sys
import os

# Add src to path to be able to import our modules
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

from fetch_domains import get_blacklist_domains
from blocker import block_domains, unblock_domains

def main():
    parser = argparse.ArgumentParser(description="A tool to block scammy domains.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Block command
    parser_block = subparsers.add_parser("block", help="Fetches the latest domain blacklist and applies it.")
    parser_block.add_argument("--hosts-file", help="Path to a custom hosts file for testing.")
    parser_block.add_argument("--no-perm-check", action="store_true", help="Skip permission checks for testing.")
    parser_block.add_argument("--limit", type=int, help="Limit the number of domains to block for testing.")

    # Unblock command
    parser_unblock = subparsers.add_parser("unblock", help="Removes the blocked domains from the hosts file.")
    parser_unblock.add_argument("--hosts-file", help="Path to a custom hosts file for testing.")
    parser_unblock.add_argument("--no-perm-check", action="store_true", help="Skip permission checks for testing.")


    args = parser.parse_args()

    if args.command == "block":
        print("Fetching domain blacklist...")
        domains = get_blacklist_domains(limit=args.limit)
        if domains:
            block_domains(domains, args.hosts_file, args.no_perm_check)
        else:
            print("Could not fetch domains. Aborting.")
    elif args.command == "unblock":
        unblock_domains(args.hosts_file, args.no_perm_check)
        print("All previously blocked domains have been unblocked.")

if __name__ == "__main__":
    main()
