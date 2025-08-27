# AutoBlock

A Python app to automatically block scamming domains from your network.

This script fetches a curated list of malicious domains and adds them to your system's `hosts` file, effectively blocking them by redirecting them to `127.0.0.1`.

## Features

- Fetches a regularly updated blacklist of scam and malware domains.
- Modifies the `hosts` file to block these domains.
- Command-line interface to block and unblock domains.
- Cross-platform (Windows, macOS, Linux).

## Installation

1.  Clone this repository:
    ```bash
    git clone https://github.com/your-username/autoblock.git
    cd autoblock
    ```

2.  Install the dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

The script requires administrator/root privileges to modify the `hosts` file.

-   **On Windows:** Open Command Prompt or PowerShell as an Administrator.
-   **On macOS/Linux:** Use `sudo`.

### To block domains:

```bash
sudo python autoblock.py block
```

This will fetch the latest domain list and add them to your `hosts` file.

### To unblock domains:

```bash
sudo python autoblock.py unblock
```

This will remove the domains added by this script from your `hosts` file.

## Automation

To make this script run automatically, you can schedule it to run at regular intervals or on network changes.

### On macOS and Linux (using cron)

You can set up a cron job to run the script periodically (e.g., daily).

1.  Open your crontab for editing:
    ```bash
    crontab -e
    ```

2.  Add a line to run the script. For example, to run it every day at midnight:
    ```cron
    0 0 * * * /usr/bin/sudo /usr/bin/python /path/to/your/autoblock.py block
    ```
    *Note: Make sure to use the absolute paths to `sudo`, `python`, and your `autoblock.py` script.*

### On Windows (using Task Scheduler)

You can use the Windows Task Scheduler to run the script automatically.

1.  Open **Task Scheduler**.
2.  Click **Create Basic Task...**.
3.  Give the task a name (e.g., "AutoBlock Domains").
4.  Set the trigger (e.g., "Daily" or "When a specific event is logged"). To run on network connection, you might need to find the appropriate event ID in the Event Viewer.
5.  For the action, select **Start a program**.
6.  For the program/script, enter the path to your `python.exe` and in the "Add arguments" box, enter the full path to `autoblock.py` followed by `block`.
7.  In the task's properties, make sure to check the box **"Run with highest privileges"** to allow the script to modify the hosts file.
