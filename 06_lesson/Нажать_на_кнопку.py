from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

driver.get("http://uitestingplayground.com/ajax")

# Нажимаем на кнопку
button = driver.find_element(By.CSS_SELECTOR, "#ajaxButton")
button.click()

# Ждем появления зеленой плашки
success_element = WebDriverWait(driver, 15).until(
    EC.visibility_of_element_located((By.CSS_SELECTOR, ".bg-success"))
)

# Получаем текст и выводим в консоль
print("Data loaded with AJAX get request.")
print(success_element.text)

driver.quit()
