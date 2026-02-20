from selenium.webdriver.common.by import By

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.cart_badge = (By.CLASS_NAME, "shopping_cart_badge")

    def add_product_by_name(self, product_name):
        # This XPath finds a div containing the product name, 
        # then finds the 'Add to cart' button inside that same container.
        xpath = f"//div[text()='{product_name}']/ancestor::div[@class='inventory_item']//button"
        self.driver.find_element(By.XPATH, xpath).click()

    def get_product_price(self, product_name):
        xpath = f"//div[text()='{product_name}']/ancestor::div[@class='inventory_item']//div[@class='inventory_item_price']"
        return self.driver.find_element(By.XPATH, xpath).text