from selenium import webdriver
import time

driver=webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/download")

driver.find_element("link text", "myfile.txt.txt").click()

time.sleep(5)
driver.quit()
