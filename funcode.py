
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

url = 'https://learn.funcode.school/login'
driver.get(url)

log = driver.find_element('xpath','//*[@id="root"]/section/form/div/div[1]/div/input')
log.send_keys('dpetrov171')

par = driver.find_element('xpath','//*[@id="root"]/section/form/div/div[2]/div/input')
par.send_keys('4575')

but = driver.find_element('xpath','//*[@id="root"]/section/form/div/div[3]/label')
but.click()

exit = driver.find_element('xpath','//*[@id="root"]/section/form/div/div[4]/button')
exit.click()
