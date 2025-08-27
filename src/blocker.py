import os
import platform
from datetime import datetime

HOSTS_PATH_WINDOWS = r"C:\Windows\System32\drivers\etc\hosts"
HOSTS_PATH_LINUX_MAC = "/etc/hosts"
REDIRECT_IP = "127.0.0.1"
START_MARKER = "# BEGIN SCAM BLOCKER"
END_MARKER = "# END SCAM BLOCKER"

def get_hosts_path(hosts_path=None):
    """
    Returns the path to the hosts file depending on the OS.
    Can be overridden by passing a path.
    """
    if hosts_path:
        return hosts_path
    if platform.system() == "Windows":
        return HOSTS_PATH_WINDOWS
    else:
        return HOSTS_PATH_LINUX_MAC

def check_permissions(no_perm_check=False):
    """
    Check if the script is run with admin/root privileges.
    Exit if not. Can be bypassed for testing.
    """
    if no_perm_check:
        return
    if os.name == 'nt': # For Windows
        try:
            with open(get_hosts_path(), 'a') as f:
                pass
        except PermissionError:
            print("Permission denied. Please run this script as an administrator.")
            exit(1)
    else: # For Unix-like systems (Linux, macOS)
        if os.geteuid() != 0:
            print("Permission denied. Please run this script with sudo.")
            exit(1)

def block_domains(domains, hosts_path=None, no_perm_check=False):
    """
    Blocks a list of domains by adding them to the hosts file.
    """
    h_path = get_hosts_path(hosts_path)
    check_permissions(no_perm_check)

    # First, unblock to clear any previous entries
    unblock_domains(h_path, no_perm_check)

    print(f"Blocking {len(domains)} domains...")
    with open(h_path, "a") as f:
        f.write(f"\n{START_MARKER}\n")
        for domain in domains:
            f.write(f"{REDIRECT_IP} {domain}\n")
        f.write(f"{END_MARKER}\n")
    print("Domains blocked successfully.")


def unblock_domains(hosts_path=None, no_perm_check=False):
    """
    Unblocks all domains previously blocked by this script.
    """
    h_path = get_hosts_path(hosts_path)
    check_permissions(no_perm_check)

    try:
        with open(h_path, "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        return # Nothing to do

    new_lines = []
    in_block = False
    cleaned = False
    for line in lines:
        if line.strip() == START_MARKER:
            in_block = True
            cleaned = True
            continue
        if line.strip() == END_MARKER:
            in_block = False
            continue
        if not in_block:
            new_lines.append(line)

    if cleaned:
        with open(h_path, "w") as f:
            f.writelines(new_lines)
        print("Previous block removed.")
