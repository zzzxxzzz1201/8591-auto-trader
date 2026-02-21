"""
cookie_manager.py — 自動擷取 8591 v3 cookie 模組

功能：
  get_cookies()                      開啟 Chrome 讓使用者手動登入，回傳 (cookie_str, login_encrypt_id)
  extract_account_from_cookies(s)    從 cookie 字串解析帳號（支援 v3 login_encrypt 和舊版 login_name）
"""

from selenium import webdriver
import re

LOGIN_URL = "https://www.8591.com.tw/v3/user/login?redirect=%2F"


def extract_account_from_cookies(cookie_str):
    """從 cookie 字串中解析帳號 ID。

    v3 格式優先抓 login_encrypt，舊版 fallback 抓 login_name。
    找不到時回傳 None。
    """
    # 嘗試 v3: login_encrypt
    match = re.search(r'login_encrypt=([^;]+)', cookie_str)
    if match:
        return match.group(1).strip()
    # fallback 舊版: login_name
    match = re.search(r'login_name=([^;]+)', cookie_str)
    if match:
        return match.group(1).strip()
    return None


def get_cookies():
    """開啟 Chrome 讓使用者手動登入 8591，擷取 cookie。

    Returns:
        tuple: (cookie_str, account_id)
            cookie_str   — 完整 cookie 字串，可直接放進 HTTP header
            account_id   — login_encrypt 或 login_name 的值
        若失敗回傳 (None, None)
    """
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

        # 優先用 JS 取得（跨 domain cookie 較完整）
        cookie_str = driver.execute_script("return document.cookie;")
        if not cookie_str:
            # fallback: Selenium API
            cookies = driver.get_cookies()
            cookie_str = "; ".join(f"{c['name']}={c['value']}" for c in cookies)

        account_id = extract_account_from_cookies(cookie_str)

        print("\n" + "=" * 50)
        print("Cookie 擷取結果")
        print("=" * 50)
        print(f"  account_id : {account_id or '(未找到)'}")
        print(f"  cookie 長度: {len(cookie_str)} 字元")
        print("=" * 50)

        return cookie_str, account_id

    except Exception as e:
        print(f"擷取 cookie 時發生錯誤: {e}")
        return None, None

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
    cookie_str, account_id = get_cookies()
    if cookie_str:
        print(f"\n取得 cookie 成功！帳號: {account_id}")
        print(f"cookie: {cookie_str}")
    else:
        print("\n取得 cookie 失敗")
