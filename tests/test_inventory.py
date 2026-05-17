from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_inventory_page(driver):

    # Abrir página
    driver.get("https://www.saucedemo.com/")

    # Login
    driver.find_element(By.ID,"user-name").send_keys("standard_user")

    driver.find_element(By.ID,"password").send_keys("secret_sauce")

    driver.find_element(By.ID,"login-button").click()

    # Esperar carga del inventario
    WebDriverWait(driver, 10).until(EC.url_contains("inventory.html"))

    
    # Validar título de página
    
    assert driver.title == "Swag Labs"

   
    # Validar productos visibles
   

    product = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_item")))

    assert product.is_displayed()

   
    # Validar menú hamburguesa
    

    menu_button = driver.find_element(By.ID,"react-burger-menu-btn")

    assert menu_button.is_displayed()

    
    # Validar filtro de productos
   

    filter_dropdown = driver.find_element(By.CLASS_NAME,"product_sort_container")

    assert filter_dropdown.is_displayed()

    
    # Validar contenedor inventario
    

    inventory_container = driver.find_element(By.ID, "inventory_container")

    assert inventory_container.is_displayed()