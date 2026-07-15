from selenium import webdriver
from selenium.webdriver.common.by import By 
import time 


def inicio_sesion_correcto():
    driver = webdriver.Chrome()
    try:

        driver.get("http://localhost/PROYECTO_KEVIN/")
        time.sleep(2)
        driver.find_element(By.ID,"nav-login").click()
        time.sleep(2)
        driver.find_element(By.ID,"login-email").send_keys("kevin@gmail")
        time.sleep(2)
        driver.find_element(By.ID,"login-password").send_keys("kevin123")
        time.sleep(2)
        driver.find_element(By.ID,"iniciarsesion").click()
        time.sleep(2)
        mensaje = driver.find_element(By.ID,"alerts-global-container").text
        if "¡Bienvenido de nuevo, kevin santiago velandia!" in mensaje.lower():
            print("PASS - Test inicio de sesion correcto")
        else:
            print ("FAIL - Test inicio de sesion ")




    finally:
        driver.quit()
inicio_sesion_correcto()



