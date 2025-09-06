from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
ec=WebDriverWait(driver,10)
driver.get("https://demo.automationtesting.in/Alerts.html")
driver.maximize_window()
alrtbtn=ec.until(EC.visibility_of_element_located((By.ID,"OKTab")))
alrtbtn.click()
s=driver.switch_to.alert.text
print(s)
driver.switch_to.alert.accept()
time.sleep(2)
"""
alrtbtncan=ec.until(EC.element_to_be_clickable((By.XPATH,"//a[@href='#CancelTab']")))
alrtbtncan.click()
alertofit=ec.until(EC.element_to_be_clickable((By.ID,"CancelTab")))
alertofit.click()
time.sleep(2)
p=driver.switch_to.alert.text
print(p)
driver.switch_to.alert.dismiss()
"""
driver.find_element(By.XPATH,"//a[@href='#CancelTab']").click()

driver.find_element(By.ID,'CancelTab').click()
time.sleep(2)
driver.switch_to.alert.dismiss()

#text

driver.find_element(By.XPATH,"//a[@href='#Textbox']").click()

driver.find_element(By.ID,'Textbox').click()
time.sleep(2)
tx = driver.switch_to.alert.text
print(tx)
driver.switch_to.alert.send_keys("Test")
driver.switch_to.alert.dismiss()
time.sleep(2)
driver.quit()

