from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time
from selenium.webdriver.remote.remote_connection import LOGGER
import logging
import pyautogui
from pyvirtualdisplay import Display

def get_time(current_place, destination):
    
    service = Service()
    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(service=service, options=options)
    #driver.set_window_size(width=5, height=5, windowHandle="current")
    driver.set_page_load_timeout(10) 
    driver.get("https://www.sbb.ch/de/kaufen/pages/fahrplan/fahrplan.xhtml")


    try:
        cookies_button = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "onetrust-accept-btn-handler"))
        )

        cookies_button.click()

    finally:
        time.sleep(3)

    try:
        from_button = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "shopForm_von_valueComp"))
        )

        from_button.clear()
        from_button.send_keys(current_place)

    finally:
        pass

    try:
        to_button = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "shopForm_nach_valueComp"))
        )

        to_button.clear()
        to_button.send_keys(destination)
    

    finally:
        pass




#add time-parameter



    try:
        search_button = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "verbindungSuchen"))
        )

        search_button.click()
    
    finally:
        pass


    next_five_times = []
    n = 0

    while n<=4:
        for _ in range(100):
            try:
                info1 = WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.ID, f"shopForm_aktuelleVerbindungen_{n}_verbindung"))
                )

                try:
                    source = info1.get_attribute("innerHTML")
                    list = source.split()
                    index = list.index("Ankunft")
                    t_an = list[index+1]
                    index2 = list.index("Abfahrt")
                    t_ab = list[index2+1]
                    next_five_times.append(t_ab)
                    next_five_times.append(t_an)
                    break

                except:
                    print("retrying")
                    next_five_times.clear()

            finally:
                pass
        
        n += 1

    print(next_five_times)
    

    time.sleep(3)
    driver.quit()
    return next_five_times

