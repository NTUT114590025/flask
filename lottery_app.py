import re
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, WebDriverException
from flask import Flask, render_template

app = Flask(__name__)


def get_power_lotto_numbers():
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=chrome_options)

    try:
        driver.get("https://www.taiwanlottery.com/")
        #等待開獎球號區塊載入(最多10秒)
        WebDriverWait(driver, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.result-balls"))
        )
        soup = BeautifulSoup(driver.page_source, "html.parser")
    finally:
        driver.quit()

    #解析
    result_balls = soup.find_all("div", class_="result-balls")
    if len(result_balls) < 2:
        raise RuntimeError("找不到威力彩開獎區塊，官網結構可能已變更。")

    result_ball = result_balls[1]
    ball_numbers = result_ball.find_all("div", class_="ball")
    if len(ball_numbers) < 7:
        raise RuntimeError("開獎號碼數量不足，官網結構可能已變更。")

    first_area = [ball.text.strip() for ball in ball_numbers[:6]]
    second_area = ball_numbers[6].text.strip()

    return first_area, second_area


@app.route("/")
def home():
    title = "台灣彩券即時開獎"
    lottery_type = "威力彩 (Power Lottery)"
    first_area = []
    second_area = ""
    error_message = None

    try:
        first_area, second_area = get_power_lotto_numbers()
    except TimeoutException:
        error_message = "連線台灣彩券官網超時，請稍後重新整理頁面。"
    except WebDriverException:
        error_message = "無法啟動瀏覽器或無法連線至網站，請檢查網路狀態。"
    except Exception as e:
        error_message = f"取得開獎資料失敗：{e}"

    return render_template(
        "index.html",
        title=title,
        lottery_type=lottery_type,
        items=first_area,
        special=second_area,
        error=error_message,
    )


if __name__ == "__main__":
    app.run(debug=True)