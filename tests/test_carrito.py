from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_add_product_to_cart(driver):

    # Abrir página
    driver.get("https://www.saucedemo.com/")

    # Login
    driver.find_element( By.ID, "user-name").send_keys("standard_user")

    driver.find_element( By.ID, "password").send_keys("secret_sauce")

    driver.find_element(By.ID, "login-button").click()

    # Esperar inventario
    WebDriverWait(driver, 10).until( EC.url_contains("inventory.html") )

    
    # Añadir producto al carrito
    

    add_to_cart_button = driver.find_element(By.ID,"add-to-cart-sauce-labs-backpack")

    add_to_cart_button.click()

    
    # Validar contador carrito
    

    cart_badge = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge")) )

    assert cart_badge.text == "1"

    
    # Navegar al carrito
    

    driver.find_element( By.CLASS_NAME, "shopping_cart_link" ).click()

    # Esperar página carrito
    WebDriverWait(driver, 10).until(EC.url_contains("cart.html"))

    
    # Validar producto en carrito
    

    product_name = driver.find_element(By.CLASS_NAME, "inventory_item_name")

    assert product_name.is_displayed()

    assert product_name.text == "Sauce Labs Backpack"