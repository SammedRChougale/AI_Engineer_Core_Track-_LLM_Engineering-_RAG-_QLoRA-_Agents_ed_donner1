# import all required libraries
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import time

    
def fetch_all_links(url):
    # 1. Initialize the Chrome driver
    driver = webdriver.Chrome()

    # 2. Open a website
    driver.get(url)

    # 3. Set webdriverwait for the code to wait at least one link is present on the page 
    wait = WebDriverWait(driver,10)

    # 4. Locate an element (like the search bar) using By.Xpath //a[@href] ensures we only get elements tat actually have links
    # The name attribute for the search box on python.org is 'q'
    all_links = wait.until(EC.presence_of_all_elements_located((By.XPATH,"//a[@href]")))

    print(f"all possible links fetched from the website (count being {len(all_links)}) are :\n")
    all_links =[link.get_attribute("href") for link in all_links if link]


    # 5. Extract te href attribute from the list of WebElements
    return all_links

def fetch_website_contents_selenium(url):
    # 1. Setup Headless Chrome (runs in background)
    chrome_options = Options()
    chrome_options.add_argument("--headless") 
    driver = webdriver.Chrome(options=chrome_options)
    
    try:
        # 2. Fetch the page
        driver.get(url)
        
        # 3. Wait briefly for JS to execute (adjust as needed)
        time.sleep(2) 
        
        # 4. Get Title and HTML
        title = driver.title if driver.title else "No title found"
        html = driver.page_source
        
        # 5. Use BeautifulSoup to clean the text (same as your original logic)
        soup = BeautifulSoup(html, "html.parser")
        if soup.body:
            for irrelevant in soup.body(["script", "style", "img", "input"]):
                irrelevant.decompose()
            text = soup.body.get_text(separator="\n", strip=True)
        else:
            text = ""
            
        return (title + "\n\n" + text)[:2_000]
        
    finally:
        driver.quit() # Always close the browser


if __name__=='__main__':
    print("fetch_all_links",fetch_all_links("https://www.selenium.dev/"))
    
