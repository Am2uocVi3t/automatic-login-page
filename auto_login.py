from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from dotenv import load_dotenv
import os
import time

def login_automation():
    load_dotenv()

    target_url = os.getenv("TARGET_URL")
    username = os.getenv("LOGIN_USERNAME")
    password = os.getenv("LOGIN_PASSWORD")


    driver = webdriver.Chrome()

    try:
        driver.get(target_url)
        time.sleep(2)

        user_field = driver.find_element(By.NAME, "email")
        pass_field = driver.find_element(By.NAME, "pass")

        user_field.send_keys(username)
        pass_field.send_keys(password)
        pass_field.send_keys(Keys.RETURN)

        print("Đã thực hiện gửi thông tin đăng nhập.")

        time.sleep(5)

    except Exception as e:
        print(f"Có lỗi xảy ra: {e}")
    finally:
        driver.quit()

if __name__ == "__main__":
    login_automation()
