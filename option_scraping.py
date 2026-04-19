#____________________________________Import______________________________________
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import pandas as pd
import time
import requests
import re

def scrape_pipeline():
    url = "https://www.nseindia.com/get-quotes/derivatives?symbol=NIFTY"
    options = Options()
    options.add_argument("--headless=new") 
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")
    driver = webdriver.Chrome(options=options)

    #______________________________________Selenium__________________________________
    print("Browser is running....")
    driver.get(url)
    print(f"Page title: {driver.title}")
    time.sleep(3)
    button = driver.find_element(By.ID, 'quote-tabs-tab-optionchain')
    button.click()
    time.sleep(3)

    html_content = driver.page_source

    driver.quit()

    # _______________________________________Scraper__________________________________
    soup = BeautifulSoup(html_content, 'html.parser')

    #Index Value
    index_val = float(soup.find('div', class_='index_value').text.replace(',', ''))
    index_val

    # 2. Find the specific container
    container = soup.find('div', class_='option-chain-container')

    if container:
        # 3. Find the table inside that container
        table = container.find('table')
        complete_table = []
        # 4. Extract rows
        for row in table.find_all('tr'):
            cells = row.find_all(['td', 'th'])
            data = [cell.text.strip() for cell in cells]
            complete_table.append(data)
            # print(data)
    else:
        print("Container not found!")
        
        
    def get_integer(s: str):
        s = str(s).strip()
        if s in ("", "-"):
            return '0'
        s = re.sub(r"[,\s]", "", s)
        return float(s)

    complete_table.pop(0)
    complete_table.pop(-1)
    columns = complete_table.pop(0)
    # print(columns)
    # print(len(complete_table))
    for i in range(len(complete_table)):
        complete_table[i] = [get_integer(val) if val != None else '0' for val in complete_table[i]]

    df = pd.DataFrame(complete_table[62: 68], columns=columns)
    df.drop("", axis=1)
    print(index_val)
    df.to_html("output.html")
    print(df)
    with open("page_content.html", "w", encoding="utf-8") as f:
        f.write(html_content)
        
        