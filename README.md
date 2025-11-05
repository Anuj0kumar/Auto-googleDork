# Google Search Automator

This Python script reads search queries from `query.txt`, replaces a placeholder (`example.com`) with your target domain, and runs each search in a new Chrome browser tab.

## Setup & Run

1.  **Install Dependencies:**
    ```bash
    pip install selenium webdriver-manager
    ```

2.  **Create `query.txt`:**
    ```
    site:example.com intitle:"index of"
    site:example.com filetype:pdf "confidential"
    ```

3.  **Edit Script:**
    * Open the `.py` script and change the `DOMAIN` variable to your target (e.g., `DOMAIN = 'testfire.net'`).

4.  **Run:**
    ```bash
    python search_google.py <domain>
    ```

The script will open Chrome, run all searches in separate tabs, and wait for you to press **Enter** in the terminal to close the browser.
