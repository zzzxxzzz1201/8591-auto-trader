from selenium import webdriver
from selenium.webdriver.common.by import By
import time

LOGIN_URL = "https://www.8591.com.tw/v3/user/login?redirect=%2F"

def get_8591_cookie():
    """開啟 8591 登入頁面，手動登入後擷取 cookie"""

    options = webdriver.ChromeOptions()
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])

    driver = webdriver.Chrome(options=options)

    try:
        driver.get(LOGIN_URL)
        print("=" * 50)
        print("請在瀏覽器中手動登入 8591")
        print("登入完成後回到這裡按 Enter")
        print("=" * 50)

        input("\n>>> 登入完成後按 Enter 擷取 cookie...")

        print("\n[1] 取得目前 URL...")
        try:
            current_url = driver.current_url
            print(f"    URL: {current_url}")
        except Exception as e:
            print(f"    取得 URL 失敗: {e}")

        print("[2] 取得 cookie...")
        try:
            cookies = driver.get_cookies()
            print(f"    取得 {len(cookies)} 個 cookie")
        except Exception as e:
            print(f"    取得 cookie 失敗: {e}")
            # 嘗試用 JavaScript 取得
            print("[2b] 改用 JavaScript 取得 cookie...")
            try:
                js_cookie = driver.execute_script("return document.cookie;")
                print(f"    JS cookie: {js_cookie}")
                return js_cookie
            except Exception as e2:
                print(f"    JS 也失敗: {e2}")
                return None

        cookie_dict = {c["name"]: c["value"] for c in cookies}
        cookie_str = "; ".join(f"{c['name']}={c['value']}" for c in cookies)

        print("\n" + "=" * 50)
        print("Cookie 擷取結果")
        print("=" * 50)

        print(f"\n  login_name : {cookie_dict.get('login_name', '(未找到)')}")
        print(f"  PHPSESSID  : {cookie_dict.get('PHPSESSID', '(未找到)')}")

        print(f"\n所有 cookie ({len(cookie_dict)} 個):")
        for name, value in sorted(cookie_dict.items()):
            print(f"  {name} = {value}")

        print(f"\n完整 cookie 字串:")
        print(f"  {cookie_str}")
        print("=" * 50)

        return cookie_str

    except Exception as e:
        print(f"發生錯誤: {e}")
        return None

    finally:
        try:
            input("\n按 Enter 關閉瀏覽器...")
        except (EOFError, KeyboardInterrupt):
            pass
        try:
            driver.quit()
        except Exception:
            pass


if __name__ == "__main__":
    cookie = get_8591_cookie()
    if cookie:
        print("\n取得 cookie 成功！")
    else:
        print("\n取得 cookie 失敗")
