# import tempfile
# from selenium import webdriver
#
# def get_driver(headless=True):
#     options = webdriver.ChromeOptions()
#
#     temp_profile = tempfile.mkdtemp()
#     options.add_argument(f"--user-data-dir={temp_profile}")
#
#     options.add_experimental_option(
#         "prefs",
#         {
#             "credentials_enable_service": False,
#             "profile.password_manager_enabled": False
#         }
#     )
#
#     options.add_argument("--disable-features=PasswordLeakDetection")
#     options.add_argument("--disable-notifications")
#
#     if headless:
#         options.add_argument("--headless=new")
#         options.add_argument("--window-size=1920,1080")  # ✅ REQUIRED
#     else:
#         options.add_argument("--start-maximized")        # ✅ UI mode
#
#     options.add_argument("--no-sandbox")
#     options.add_argument("--disable-dev-shm-usage")
#
#     driver = webdriver.Chrome(options=options)
#     return driver


from selenium import webdriver

def get_driver(headless=True):
    options = webdriver.EdgeOptions()

    # Headless config
    if headless:
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
    else:
        options.add_argument("--start-maximized")

    # Disable Edge password / notifications
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-infobars")
    options.add_argument("--disable-features=msEdgePasswordManager")

    driver = webdriver.Edge(options=options)
    return driver
