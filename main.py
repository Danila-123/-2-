
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
"""urls = ['https://algoritmika.org/ru',
        'https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B3%D0%BB%D0%B0%D0%B2%D0%BD%D0%B0%D1%8F_%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B8%D1%86%D0%B0',
        'https://yandex.ru/games/',
        'https://learn.funcode.school/theory?lessonId=5331&courseId=326',
        'ftp://github.com/Danila-123/Test']

for url in urls:
    try:
        driver.get(url)
        sleep(3)  
    except:
        print("SyntaxError: unterminated triple-quoted string literal (detected at line 28)")
  driver.get(url)
    driver.find_element(By.ID,'password').send_keys('your password')

    driver.find_element(By.Log,'login_field').send_keys('your login')

    driver.find_element(By.LINK_TEXT,'Sing in').click()
    sleep(10)"""



url = 'https://github.com/login'
driver.get(url)
driver.find_element(By.ID,'password').send_keys('10436881043688D')

driver.find_element(By.ID,'login_field').send_keys('Danila-123')

driver.find_element(By.LINK_TEXT,'Sing in').click()
sleep(10)









#driver.get(url)
#driver.refresh(url)
#driver.get_screenshot_as_file('image.png')/driver.save_screenshot(url)
#driver.forward(url)
#driver.back(url)
#driver.close(url)
#driver.quit(url)
