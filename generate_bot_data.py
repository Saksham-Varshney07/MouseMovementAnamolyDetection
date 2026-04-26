import time
import json
import os
import traceback
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.actions.action_builder import ActionBuilder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
html_path = os.path.join(BASE_DIR, 'data_collector.html')
HTML_FILE_PATH = f"file:///{html_path.replace(os.sep, '/')}"
DATASET_DIR = os.path.join(BASE_DIR, 'dataset', 'bot')
os.makedirs(DATASET_DIR, exist_ok=True)

def run_bot_session(driver, session_id):
    print(f'Running bot session {session_id}...', flush=True)
    driver.get(HTML_FILE_PATH)
    print(f'  - Page title: {driver.title}', flush=True)
    print(f'  - Current URL: {driver.current_url}', flush=True)
    ActionBuilder(driver).clear_actions()
    wait = WebDriverWait(driver, 10)
    start_btn = wait.until(EC.presence_of_element_located((By.ID, 'start-btn')))
    ActionChains(driver).move_to_element(start_btn).perform()
    btn_loc = start_btn.location
    btn_size = start_btn.size
    curr_x = btn_loc['x'] + btn_size['width'] / 2
    curr_y = btn_loc['y'] + btn_size['height'] / 2
    driver.execute_script('arguments[0].click();', start_btn)
    for target_idx in range(1, 6):
        print(f'  - Targeting #{target_idx}...', flush=True)
        xpath = f"//div[contains(@class, 'target') and text()='{target_idx}']"
        target = wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
        loc = target.location
        sz = target.size
        target_x = loc['x'] + sz['width'] / 2
        target_y = loc['y'] + sz['height'] / 2
        time.sleep(0.2)
        steps = 20
        start_x = curr_x
        start_y = curr_y
        print(f'    - Moving from ({int(start_x)}, {int(start_y)}) to ({int(target_x)}, {int(target_y)})...', flush=True)
        for step in range(1, steps + 1):
            step_x = start_x + (target_x - start_x) * (step / steps)
            step_y = start_y + (target_y - start_y) * (step / steps)
            dx = int(step_x) - int(curr_x)
            dy = int(step_y) - int(curr_y)
            if dx != 0 or dy != 0:
                ActionChains(driver).move_by_offset(dx, dy).perform()
                curr_x += dx
                curr_y += dy
            time.sleep(0.02)
        print(f'    - Clicking target...', flush=True)
        ActionChains(driver).move_to_element(target).click().perform()
        curr_x = target_x
        curr_y = target_y
    wait.until(lambda d: len(d.find_element(By.ID, 'json-output').get_attribute('value')) > 100)
    raw_data = driver.find_element(By.ID, 'json-output').get_attribute('value')
    data = json.loads(raw_data)
    data['metadata']['label'] = 'linear_bot'
    filename = f'bot_trajectory_{session_id}_{int(time.time())}.json'
    filepath = os.path.join(DATASET_DIR, filename)
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)
    print(f'✅ Saved bot session {session_id} to {filepath}\n', flush=True)
if __name__ == '__main__':
    print('🤖 Starting Bot Simulation...')
    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(options=options)
    try:
        for i in range(1, 101):
            run_bot_session(driver, i)
            time.sleep(1)
    except Exception:
        print(f'An error occurred:\n{traceback.format_exc()}')
        try:
            driver.save_screenshot('error_screenshot.png')
            print('  - Saved error_screenshot.png', flush=True)
        except:
            pass
    finally:
        driver.quit()
        print('Simulation Complete!')