

from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

#url = 'https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B3%D0%BB%D0%B0%D0%B2%D0%BD%D0%B0%D1%8F_%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B8%D1%86%D0%B0'
#driver.get(url)
#product_name = driver.find_elements('xpath','//*[@id="Избранная_статья_Чёрный_эму"]/div[2]/a')
#picture = driver.find_elements('xpath','//*[@id="main-tfa"]/div[1]/figure/a/img')
#sleep(60)
#with open('wiki_img.txt','//a') as f:
 #       f.write(a.text)

url = 'https://ru.wikipedia.org/wiki/%D0%97%D0%B0%D0%B3%D0%BB%D0%B0%D0%B2%D0%BD%D0%B0%D1%8F_%D1%81%D1%82%D1%80%D0%B0%D0%BD%D0%B8%D1%86%D0%B0'
driver.get(url)

ps = driver.find_elements('xpath','//p')
for p in ps:
    with open('wiki.txt','a',encoding='UTF=8') as f:
        f.write(p.text)

sendings = driver.find_elements('xpath','//a')
for element in sendings:
    print(element.get_attribute('href'))
    with open('wiki_img.txt','a',encoding='UTF=8') as f:
        f.write(element.get_attribute('href'))

sleep(60)
