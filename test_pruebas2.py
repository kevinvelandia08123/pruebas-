from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_datos():
    driver = webdriver.Chrome()

    try:
        driver.get("http://localhost/PROYECTO_KEVIN/")

        WebDriverWait(driver,10).until(
            EC.element_to_be_clickable((By.ID, "nav-login"))
        ).click()

        WebDriverWait(driver,10).until(
            EC.presence_of_element_located((By.ID, "login-email"))
        ).send_keys("kevin@gmail")

        WebDriverWait(driver,10).until(
            EC.presence_of_element_located((By.ID, "login-password"))
        ).send_keys("123456")

        WebDriverWait(driver,10).until(
            EC.element_to_be_clickable((By.ID, "button-iniciosesion"))
        ).click()

        WebDriverWait(driver,10).until(
            EC.element_to_be_clickable((By.ID, "nav-profile-trigger"))
        ).click()

        WebDriverWait(driver,10).until(
            EC.presence_of_element_located((By.ID, "prof-telefono"))
        ).send_keys("34567890112")

        WebDriverWait(driver,10).until(
            EC.element_to_be_clickable((By.ID, "cambio_"))
        ).click()


        mensaje = WebDriverWait(driver,10).until(
            EC.presence_of_element_located((By.ID, "perfil"))
        ).text

        assert "datos de perfil" in mensaje.lower()

        print("PASS")

    finally:
        driver.quit()



def test_contraseña():
    driver = webdriver.Chrome()

    try:
        driver.get("http://localhost/PROYECTO_KEVIN/")

        WebDriverWait(driver,10).until(
            EC.element_to_be_clickable((By.ID, "nav-login"))
        ).click()

        WebDriverWait(driver,10).until(
            EC.presence_of_element_located((By.ID, "login-email"))
        ).send_keys("kevin@gmail")

        WebDriverWait(driver,10).until(
            EC.presence_of_element_located((By.ID, "login-password"))
        ).send_keys("123456")

        WebDriverWait(driver,10).until(
            EC.element_to_be_clickable((By.ID, "button-iniciosesion"))
        ).click()

        WebDriverWait(driver,10).until(
            EC.element_to_be_clickable((By.ID, "nav-profile-trigger"))
        ).click()

        WebDriverWait(driver,10).until(
            EC.presence_of_element_located((By.ID, "pass-old"))
        ).send_keys("123456")

        WebDriverWait(driver,10).until(
            EC.presence_of_element_located((By.ID, "pass-new"))
        ).send_keys("1234567")

        WebDriverWait(driver,10).until(
            EC.presence_of_element_located((By.ID, "pass-new-confirm"))
        ).send_keys("1234567")

        WebDriverWait(driver,10).until(
            EC.element_to_be_clickable((By.ID, "cambio_2"))
        ).click()


        mensaje = WebDriverWait(driver,10).until(
            EC.presence_of_element_located((By.ID, "perfil2"))
        ).text

        assert "cambiar contraseña" in mensaje.lower()

        print("PASS")

    finally:
        driver.quit()



