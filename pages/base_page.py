from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from conftest import *
from locators.base_page_global_locators import *


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    def click_element(self, locator):
        self.driver.find_element(*locator).click()

    def find_one_element(self, locator):
        return self.driver.find_element(*locator)
    
    def find_all_elements(self, locator):
        return self.driver.find_elements(*locator)
    
    def wait_element_for_load(self, locator):
        WebDriverWait(self.driver, 30).until(expected_conditions.visibility_of_element_located(locator))

    def wait_element_to_be_clickable(self, locator):
        WebDriverWait(self.driver, 30).until(expected_conditions.element_to_be_clickable(locator))

    def wait_element_to_disappear(self, locator):
        WebDriverWait(self.driver, 30).until(expected_conditions.invisibility_of_element_located(locator))

    def wait_global_modals_to_disappear(self):
        modals = self.find_all_elements(hidden_global_modal)
        for modal in modals:
            WebDriverWait(self.driver, 10).until(expected_conditions.invisibility_of_element(modal))

    def wait_input_to_be_active(self, locator, active_status):
        WebDriverWait(self.driver, 10).until(lambda driver: active_status in driver.find_element(*locator).get_attribute("class"))

    def wait_text_to_appear(self, locator, expected_text):
        WebDriverWait(self.driver, 5).until(lambda driver: driver.find_element(*locator).text == expected_text)

    def send_keys(self, locator, data):
        self.driver.find_element(*locator).send_keys(data)

    def get_current_url(self):
        return self.driver.current_url

    def drag_item(self, element, place):
        #тут пытался через actionchains но фокс и тут преподносил сюрпризы, единственное решение нашел как и в случае со скроллом в теории
        #сделать js-вставку. Не уверен, что она самая оптимальная, так js пока довольно темный лес.
        js_code_to_drag = """
        function triggerDragAndDrop(sourceNode, destinationNode) {
            const dataTransfer = new DataTransfer();
            
            const fireEvent = (type, node) => {
                const event = new DragEvent(type, {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer: dataTransfer
                });
                node.dispatchEvent(event);
            };
            
            fireEvent('dragstart', sourceNode);
            fireEvent('dragenter', destinationNode);
            fireEvent('dragover', destinationNode);
            fireEvent('drop', destinationNode);
            fireEvent('dragend', sourceNode);
        }
        triggerDragAndDrop(arguments[0], arguments[1]);
        """
        element_to_drag = self.find_one_element(element)
        place_to_drag = self.find_one_element(place)
        self.driver.execute_script(js_code_to_drag, element_to_drag, place_to_drag)