import allure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager


def before_scenario(context, scenario):
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")

    service = Service(ChromeDriverManager().install())
    context.driver = webdriver.Chrome(service=service, options=options)
    context.driver.implicitly_wait(0)


def after_step(context, step):
    if step.status == "failed":
        allure.attach(
            context.driver.get_screenshot_as_png(),
            name=f"FAILED — {step.name}",
            attachment_type=allure.attachment_type.PNG,
        )


def after_scenario(context, scenario):
    context.driver.quit()
