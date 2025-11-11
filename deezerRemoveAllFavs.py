from private import email_to_enter, password_to_enter
import time
from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeoutError

WAIT_SECONDS = 1  # how long to wait between cycles
timeout_num = 5000000

URL = "https://www.deezer.com/en/"  # replace with your target site

def waitAndClick(page, xpath, timeout = timeout_num):
    print("Waiting for xpath ", xpath)
    page.wait_for_selector(f"xpath={xpath}", timeout=timeout_num)
    print("Clicking ", xpath)
    page.click(f"xpath={xpath}", timeout=timeout_num)

def run(playwright):
    browser = playwright.firefox.launch(headless=False)
    context = browser.new_context(viewport={"width": 1920, "height": 1080})
    page = context.new_page()

    page.goto(URL)

    accept_cookies = r'//*[@id="gdpr-btn-accept-all"]'
    log_in = r'//*[@id="topbar-login-button"]'
    log_in_with_email = "/html/body/div[1]/div/div[2]/div/form/div/button[2]"

    email_entry = r'//*[@id="email"]'
    password_entry = r'//*[@id="password"]'

    log_in_button = "/html/body/div[1]/div/div[2]/div/form/div/button[1]"
    favorite_tracks = "/html/body/div[1]/div/div[6]/div/div[1]/div/nav/div/ul/li[2]/a"
    favorites_button = "/html/body/div[1]/div/div[5]/div/div[1]/div/a[3]/h2"
    checkbox_xpath = "/html/body/div[1]/div/div[6]/div/div[2]/div/div/div[2]/div[2]/div[2]/div/div/div[1]/div/div[7]/div/label/span"
    dropdown_xpath = "/html/body/div[1]/div/div[6]/div/div[2]/div/div/div[2]/div[2]/div[1]/div[7]/span/div/div[1]/div/button"
    delete_xpath = "//span[contains(text(), 'Delete from my favourites')]"


    time.sleep(2)

    # acccept cookuies
    waitAndClick(page, accept_cookies)

    # log in
    waitAndClick(page, log_in)

    # accept again wtf
    waitAndClick(page, accept_cookies)

    # pres log in with email
    waitAndClick(page, log_in_with_email)

    # email entry
    page.wait_for_selector(f"xpath={email_entry}", timeout=timeout_num)
    page.fill(f"xpath={email_entry}", email_to_enter)

    # password entry
    page.wait_for_selector(f"xpath={password_entry}", timeout=timeout_num)
    page.fill(f"xpath={password_entry}", password_to_enter)

    # log in button
    waitAndClick(page, log_in_button)

    # Step 0: click checkbox
    waitAndClick(page, favorites_button)

    # Step 0: click checkbox
    waitAndClick(page, favorite_tracks)
    print("Clicked favorite tracks")

    time.sleep(2)

    page.keyboard.press("F11")
    page.evaluate("document.documentElement.requestFullscreen()")

    cycle = 1
    while True:
        try:
            print(f"\n--- Cycle {cycle} ---")

            # Step 1: click checkbox
            waitAndClick(page, checkbox_xpath)
            print("Clicked checkbox")

            # Step 2: open dropdown
            waitAndClick(page, dropdown_xpath)
            print("Opened dropdown")

            # Step 3: delete from favorites
            waitAndClick(page, delete_xpath)
            

            
            print("Deleted from favorites")

            # Wait before repeating
            print(f"Waiting {WAIT_SECONDS} seconds before next cycle...")
            time.sleep(WAIT_SECONDS)
            cycle += 1

        except PlaywrightTimeoutError:
            print("❌ Element not found — stopping loop.")
            new = "//button[@aria-label='Remove from Favourite tracks']"
            
            try:
                button = page.locator(new)
                button.wait_for(state="visible")
                button.click()
                #waitAndClick(page, new, timeout=8000)
                print("Recovering!!!")
                continue
            except Exception as e:
                print("Failed to recover")
                time.sleep(500000)
                break

        except Exception as e:
            print(f"⚠️ Unexpected error: {e}")
            break

    context.close()
    browser.close()
    print("✅ Script finished.")

with sync_playwright() as playwright:
    run(playwright)
