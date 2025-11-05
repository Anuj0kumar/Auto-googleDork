import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import sys
# The file contain search queries
query_file = 'query.txt'
if len(sys.argv) < 2:
    print("Usage: python script.py <domain>")
    print("Example: python script.py testfire.net")
    exit()

DOMAIN = sys.argv[1] 

try:
    with open(query_file, 'r') as f:   
        queries = [line.strip().replace('example.com', DOMAIN) for line in f.readlines() if line.strip()]
    
    if not queries:
        print(f"No queries found in {query_file}.")
        exit()
    print(f"--- Found {len(queries)} queries. Starting browser... ---")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)    
   
    is_first_tab = True 

    for query in queries:
        if is_first_tab:           
            print(f"Searching for: '{query}'")
            driver.get("https://www.google.com")
            is_first_tab = False
        else:
            print(f"Searching for: '{query}' in a new tab")
            driver.execute_script("window.open('');")
            driver.switch_to.window(driver.window_handles[-1])
            driver.get("https://www.google.com")
        time.sleep(1)         
        
        try:
            search_box = driver.find_element(By.NAME, "q")
            search_box.send_keys(query)
            search_box.send_keys(Keys.ENTER)
            
        except Exception as e:
            print(f"Could not find search box for query '{query}': {e}")
            
        time.sleep(5) 
    
    print("--- All searches complete! ---")
    driver.switch_to.window(driver.window_handles[0])
    
    input("Press Enter in this terminal to close the browser...")
    
except FileNotFoundError:
    print(f"Error: The file '{query_file}' was not found.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
  
    if 'driver' in locals():
        driver.quit()
    print("Browser closed.")


