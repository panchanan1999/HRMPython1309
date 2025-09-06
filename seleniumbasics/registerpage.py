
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
driver.get("https://demo.automationtesting.in/Index.html")
driver.maximize_window()
q=driver.current_url
if q== "https://demo.automationtesting.in/Index.html":
    print("We are on the right url")
else:
    print("We are on the wrong url")
p=driver.title
if p== "Index":
    print("We are on the right page")
else:
    print("Please check the url")
#a=driver.find_element(By.XPATH, "//input[@id='email']")
email_box=ec.until(EC.visibility_of_element_located(("id","email")))
email_box.send_keys("panchamandal64@gmail.com")
time.sleep(1)
click_button=ec.until(EC.element_to_be_clickable(("xpath","//img[@src='enter.png']")))
click_button.click()
Fname_box=ec.until(EC.visibility_of_element_located(("xpath","//input[@placeholder='First Name']")))
Fname_box.send_keys("panchanan")
time.sleep(1)
Lname_box=ec.until(EC.visibility_of_element_located(("xpath","//input[@placeholder='Last Name']")))
Lname_box.send_keys("Mandal")
time.sleep(1)
Adr_box=ec.until(EC.visibility_of_element_located(("xpath","//textarea[@ng-model='Adress']")))
Adr_box.send_keys("Ranapur,Nimatala,daspur,Paschimmedinipur")
time.sleep(1)
eml_box=ec.until(EC.visibility_of_element_located(("xpath","//input[@type='email']")))
eml_box.send_keys("ronimandal848@gmail.com")
time.sleep(1)
phn_box=ec.until(EC.visibility_of_element_located(("xpath","//input[@type='tel']")))
phn_box.send_keys("8488973258")
time.sleep(1)
Genderbtns=ec.until(EC.visibility_of_all_elements_located(("xpath","//input[@type='radio']")))
for rb in Genderbtns:
    if rb.get_attribute("Value")=="Male":
        rb.click()
        break
time.sleep(1)
Hobbies_check_box=ec.until(EC.visibility_of_all_elements_located(("xpath","//input[@type='checkbox']")))
for rb in Hobbies_check_box:
    if rb.get_attribute("value")=="Movies":
        rb.click()
        break
time.sleep(3)
lng_drop_checkbox=ec.until(EC.visibility_of_element_located(("xpath","//div[@id='msdd']")))
lng_drop_checkbox.click()
time.sleep(3)
lang_drop=ec.until(EC.visibility_of_all_elements_located(("xpath","//li[@class='ng-scope']/a")))
for rb in lang_drop:
    if rb.text=="English":
        rb.click()
        break


time.sleep(3)
skills_drop=ec.until(EC.visibility_of_element_located(("xpath","//select[@id='Skills']")))
sel=Select(skills_drop)
sel.select_by_value("C")
time.sleep(3)
cnty_drop=ec.until(EC.visibility_of_element_located(("xpath","//select[@id='country']")))
sel=Select(cnty_drop)
sel.select_by_value("Denmark")
time.sleep(3)
date_year=ec.until(EC.visibility_of_element_located(("xpath","//select[@placeholder='Year']")))
#sel.select_by_value("")
date_month=ec.until(EC.visibility_of_element_located(("xpath","//select[@placeholder='Month']")))
date_day=ec.until(EC.visibility_of_element_located(("xpath","//select[@placeholder='Day']")))
sel=Select(date_year)
sel.select_by_value("1999")
time.sleep(3)
sel=Select(date_month)
sel.select_by_index(9)
time.sleep(3)
sel=Select(date_day)
sel.select_by_value("13")
password_box=ec.until(EC.visibility_of_element_located(("xpath","//input[@id='firstpassword']")))
password_box.send_keys("pan@1309")

time.sleep(3)
confirm_password=ec.until(EC.element_to_be_clickable(("xpath","//input[@id='secondpassword']")))
confirm_password.send_keys("pan@1309")

submit=ec.until(EC.element_to_be_clickable(("xpath","//button[@type='submit']")))
submit.click()
time.sleep(10)

"""
if(p=="Google"):
    print("We are in the right place")
s=driver.current_url
print(s)
driver.maximize_window()
"""
