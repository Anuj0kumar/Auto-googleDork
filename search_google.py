import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# The file containing your search queries
query_file = 'query.txt'

# Variable for the domain to replace 'example.com' in queries
DOMAIN = 'testfire.net'

try:
    # --- 1. Read Queries ---
    with open(query_file, 'r') as f:
        # Read all lines and skip any empty ones, replace 'example.com' with DOMAIN
        queries = [line.strip().replace('example.com', DOMAIN) for line in f.readlines() if line.strip()]
    
    if not queries:
        print(f"No queries found in {query_file}.")
        exit()

    print(f"--- Found {len(queries)} queries. Starting browser... ---")

    # --- 2. Set up the WebDriver ---
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)

    # --- 3. Loop and Search ---
    
    # We'll use this to keep track of which tab we are on
    is_first_tab = True 

    for query in queries:
        if is_first_tab:
            # For the first query, just use the tab that's already open
            print(f"Searching for: '{query}'")
            driver.get("https://www.google.com")
            is_first_tab = False
        else:
            # For all other queries, open a new tab
            print(f"Searching for: '{query}' in a new tab")
            
            # Open a new blank tab
            driver.execute_script("window.open('');")
            
            # Switch to the new tab (it's always the last one)
            driver.switch_to.window(driver.window_handles[-1])
            
            # Go to Google
            driver.get("https://www.google.com")

        # Wait a second for the page to load
        time.sleep(1) 
        
        try:
            # Find the search bar element (by name 'q')
            search_box = driver.find_element(By.NAME, "q")
            
            # Type the query into the search bar
            search_box.send_keys(query)
            
            # Press the "Enter" key
            search_box.send_keys(Keys.ENTER)
            
        except Exception as e:
            print(f"Could not find search box for query '{query}': {e}")
        
        # Wait a tiny bit for the new tab to be ready
        time.sleep(5) 
    
    print("--- All searches complete! ---")
    
    # Switch back to the very first tab (optional, but tidy)
    driver.switch_to.window(driver.window_handles[0])
    
    # Keep the browser open with all tabs
    input("Press Enter in this terminal to close the browser...")

except FileNotFoundError:
    print(f"Error: The file '{query_file}' was not found.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    # This ensures the browser closes when you press Enter
    if 'driver' in locals():
        driver.quit()
    print("Browser closed.")
