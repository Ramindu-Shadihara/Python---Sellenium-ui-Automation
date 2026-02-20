import json
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from Pages.login_page import LoginPage
from Pages.inventory_page import InventoryPage

# 1. User Input
target_product = input("Enter the exact name of the product (e.g., Sauce Labs Backpack): ")

with open('config/config.json') as f:
    config = json.load(f)

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.implicitly_wait(5)

try:
    # --- LOGIN ---
    login = LoginPage(driver)
    driver.get(config['url'])
    login.enter_username(config['username'])
    login.enter_password(config['password'])
    login.click_login()

    # --- ACTION ---
    inventory = InventoryPage(driver)
    
    print(f"Searching for {target_product}...")
    price = inventory.get_product_price(target_product)
    inventory.add_product_by_name(target_product)
    
    print(f"Found {target_product} at {price}. Added to cart.")

    # --- EXCEL EXPORT ---
    data = {
        "Product Name": [target_product],
        "Price": [price],
        "Status": ["Added to Cart"]
    }
    
    df = pd.DataFrame(data)
    df.to_excel("product_report.xlsx", index=False)
    print("Report saved to product_report.xlsx!")

finally:
    driver.quit()