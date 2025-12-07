from bs4 import BeautifulSoup
import os

# ------------------------------
#  NORMAL SCRAPER (using HTML files)
# ------------------------------
def scrape_vehicle_number(vehicle_no):
    """
    This reads demo HTML files (simulated scraping)
    """
    file_path = f"demo_data/{vehicle_no}.html"

    if not os.path.exists(file_path):
        return None   # Flask will show error message

    with open(file_path, "r", encoding="utf-8") as f:
        html = f.read()

    soup = BeautifulSoup(html, "html.parser")

    # Extract fields safely
    data = {
        "vehicle_no": vehicle_no,
        "owner": soup.find("span", id="owner").text if soup.find("span", id="owner") else "Not Available",
        "model": soup.find("span", id="model").text if soup.find("span", id="model") else "Not Available",
        "reg_date": soup.find("span", id="regdate").text if soup.find("span", id="regdate") else "Not Available",
        "fuel": soup.find("span", id="fuel").text if soup.find("span", id="fuel") else "Not Available",
    }

    return data


# ------------------------------
#  SELENIUM DEMO (OPTIONAL)
# ------------------------------
def selenium_demo():
    """
    Opens Vahan dashboard — waits for user to manually solve CAPTCHA.
    """
    try:
        from selenium import webdriver
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC

        driver = webdriver.Chrome()
        driver.get("https://vahan.parivahan.gov.in/vahan4dashboard/")

        print("Page opened. Solve CAPTCHA manually if shown...")

        WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.CLASS_NAME, "main-content"))
        )

        print("Main content loaded.")
        print("Sleeping for manual check...")
        driver.implicitly_wait(10)

        title = driver.title

        driver.quit()
        return title

    except Exception as e:
        return str(e)
