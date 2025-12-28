
import pickle
from operator import itemgetter
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()




url = 'https://www.youtube.com/@algoritmika_mgn/videos'
driver.get(url)

meta_info_len = 0
xpath = '//*[@id="page-manager"]/ytd-browse[1]//div[@id="meta"]'

meta_info = driver.find_elements('xpath', xpath)

while meta_info_len != len(meta_info):
    meta_info_len = len(meta_info)
    driver.find_element('xpath','/html/body').send_keys(Keys.CONTROL + Keys.END)
    sleep(3)
    meta_info = driver.find_elements('xpath', xpath)

lst = []
for info in meta_info:
    lst.append(info.text)





with open('data.pickle','rb') as f:
    data = pickle.load(f)

end_data = []
view_count = 0
for text in data[1:]:
    title, views, _ = text.split('/n')
    number = views.split(' ')[0]
    if 'тыс' in views:
        views = int(float(number.replace(',','.')) * 1000)
    else:
        views = int(number)
    views_count += views
    end_data.append([title, views])

end_data = sorted(end_data, key=itemgetter(1),reverse=True)