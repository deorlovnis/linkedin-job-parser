from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

options = Options()
options.add_argument("--headless")
driver = webdriver.Firefox(options=options)

# close popups

job_url = "https://www.linkedin.com/jobs/view/4281925454"
driver.get(job_url)


try:
    WebDriverWait(driver, 2)
    ActionChains(driver)\
        .send_keys(webdriver.Keys.ESCAPE)\
        .perform()
    
    ActionChains(driver)\
        .send_keys(webdriver.Keys.ESCAPE)\
        .perform()

    driver.implicitly_wait(5)

    button = WebDriverWait(driver, 1).until(
        EC.presence_of_element_located((By.CLASS_NAME, "show-more-less-html__button"))
    )

    button.click()

    job_description = driver.find_elements(By.CLASS_NAME, "show-more-less-html")
    print(job_description)

    title = driver.find_element(By.CLASS_NAME, 'top-card-layout__title')

    company = driver.find_element(By.CLASS_NAME, 'topcard__org-name-link')

    location = driver.find_element(By.CLASS_NAME, 'topcard__flavor--bullet')

    criteria_list = driver.find_elements(By.CLASS_NAME, 'description__job-criteria-item')
    
    print("\nJob Criteria:")
    for criteria in criteria_list:
        criteria_title = criteria.find_element(By.CLASS_NAME, 'description__job-criteria-subheader')
        criteria_value = criteria.find_element(By.CLASS_NAME, 'description__job-criteria-text')
        print(f"{criteria_title.text}: {criteria_value.text}")

    print(f"location: {location.text}")
    print(f"company: {company.text}")
    print(f"title: {title.text}")
    print('description:\n')
    for i in job_description:
        print(i.text)
except Exception as e:
    print(f"Error: {e}")

driver.quit()