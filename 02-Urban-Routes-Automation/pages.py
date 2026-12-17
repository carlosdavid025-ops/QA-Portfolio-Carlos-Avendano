from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class UrbanRoutesPage:
    # --- Localizadores ---
    from_field = (By.ID, "from")
    to_field = (By.ID, "to")

    # Botón principal para pedir taxi (apunta al botón del panel)
    call_taxi_button = (By.XPATH, '//button[contains(@class, "button round") and text()="Pedir un taxi"]')

    # Tarjeta de tarifa Comfort
    comfort_tariff_button = (
        By.XPATH,
        "//div[contains(@class, 'tcard') and .//div[contains(@class, 'tcard-title') and normalize-space()='Comfort']]"
    )

    # Modal Teléfono
    phone_button = (By.CLASS_NAME, "np-text")
    phone_input = (By.ID, "phone")
    phone_next_button = (By.XPATH, '//button[text()="Siguiente"]')
    code_input = (By.ID, "code")
    code_confirm_button = (By.XPATH, '//button[text()="Confirmar"]')
    phone_close_button = (By.XPATH, '//div[contains(@class, "modal")]//button[contains(@class, "close-button")]')

    # Modal Tarjeta de Crédito
    payment_method_button = (By.CLASS_NAME, "pp-text")
    payment_method_value = (By.CLASS_NAME, "pp-value-text")
    add_card_button = (By.CLASS_NAME, "pp-plus-container")
    card_number_input = (By.ID, "number")
    card_code_input = (By.XPATH, '//input[@id="code" and @name="code"]')
    card_submit_button = (By.XPATH, '//button[text()="Agregar"]')
    close_payment_modal_button = (By.XPATH, '//div[@class="payment-picker open"]//button[@class="close-button section-close"]')

    # Requisitos adicionales
    driver_comment_input = (By.ID, "comment")
    tissues_switch = (By.XPATH, '//div[text()="Manta y pañuelos"]/following-sibling::div//span[@class="slider round"]')
    tissues_checkbox = (By.XPATH, '//div[text()="Manta y pañuelos"]/following-sibling::div//input[@type="checkbox"]')
    ice_cream_plus_button = (By.XPATH, '//div[text()="Helado"]/following-sibling::div//div[@class="counter-plus"]')
    ice_cream_count = (By.XPATH, '//div[text()="Helado"]/following-sibling::div//*[contains(@class, "counter-value")]')
    order_taxi_button = (By.CLASS_NAME, "smart-button")
    order_modal = (By.CLASS_NAME, "order-header")

    # Capa modal flotante
    overlay = (By.CLASS_NAME, "overlay")

    def __init__(self, driver):
        self.driver = driver

    # --- Utilidades ---
    def _wait(self, timeout=10):
        return WebDriverWait(self.driver, timeout)

    def wait_for_overlay_to_disappear(self):
        """Espera a que cualquier modal o pantalla de carga transparente desaparezca."""
        self._wait().until(EC.invisibility_of_element_located(self.overlay))

    # --- Dirección ---
    def set_route(self, from_address, to_address):
        self._wait().until(EC.element_to_be_clickable(self.from_field)).send_keys(from_address)
        self._wait().until(EC.element_to_be_clickable(self.to_field)).send_keys(to_address)

    def get_from_address(self):
        return self.driver.find_element(*self.from_field).get_attribute("value")

    def get_to_address(self):
        return self.driver.find_element(*self.to_field).get_attribute("value")

    def click_call_taxi_button(self):
        """Hace clic en 'Pedir un taxi' para abrir el panel de tarifas."""
        self.wait_for_overlay_to_disappear()
        self._wait().until(EC.element_to_be_clickable(self.call_taxi_button)).click()

    # --- Tarifa ---
    def select_comfort_tariff(self):
        self._wait(15).until(EC.element_to_be_clickable(self.comfort_tariff_button)).click()

    def is_comfort_tariff_selected(self):
        card = self._wait().until(EC.visibility_of_element_located(self.comfort_tariff_button))
        return "active" in card.get_attribute("class").split()

    # --- Teléfono ---
    def request_phone_code(self, phone_number):
        """Abre el modal, escribe el teléfono y solicita el código SMS."""
        self.wait_for_overlay_to_disappear()
        self._wait().until(EC.element_to_be_clickable(self.phone_button)).click()
        phone_field = self._wait().until(EC.element_to_be_clickable(self.phone_input))
        phone_field.clear()
        phone_field.send_keys(phone_number)
        self._wait().until(lambda d: phone_field.get_attribute("value") == phone_number)
        self._click_visible(self.phone_next_button)
        # El código SMS solo se genera cuando el modal de código aparece
        self._wait().until(EC.visibility_of_element_located(self.code_input))

    def _click_visible(self, locator):
        """Hace clic en el primer elemento visible y habilitado del localizador
        (evita tocar un botón oculto con el mismo texto)."""
        def _find(driver):
            for element in driver.find_elements(*locator):
                if element.is_displayed() and element.is_enabled():
                    return element
            return False
        self._wait().until(_find).click()

    def get_phone_input_value(self):
        return self.driver.find_element(*self.phone_input).get_attribute("value")

    def is_code_input_visible(self):
        return self._wait().until(EC.visibility_of_element_located(self.code_input)).is_displayed()

    def confirm_phone_code(self, sms_code):
        """Ingresa el código recuperado y confirma."""
        code_field = self._wait().until(EC.element_to_be_clickable(self.code_input))
        code_field.clear()
        code_field.send_keys(sms_code)
        self._click_visible(self.code_confirm_button)
        self.wait_for_overlay_to_disappear()

    def get_phone_button_text(self):
        return self.driver.find_element(*self.phone_button).text.strip()

    # --- Tarjeta ---
    def add_credit_card(self, card_number, card_code):
        """Agrega método de pago con tarjeta y cierra el modal de pagos."""
        self.wait_for_overlay_to_disappear()
        self._wait().until(EC.element_to_be_clickable(self.payment_method_button)).click()
        self._wait().until(EC.element_to_be_clickable(self.add_card_button)).click()

        self._wait().until(EC.element_to_be_clickable(self.card_number_input)).send_keys(card_number)
        code_input = self._wait().until(EC.element_to_be_clickable(self.card_code_input))
        code_input.send_keys(card_code)

        # Cambiar el foco con TAB para habilitar el botón 'Agregar'
        code_input.send_keys(Keys.TAB)

        self._wait().until(EC.element_to_be_clickable(self.card_submit_button)).click()
        self._wait().until(EC.element_to_be_clickable(self.close_payment_modal_button)).click()
        self.wait_for_overlay_to_disappear()

    def get_payment_method_text(self):
        return self._wait().until(EC.visibility_of_element_located(self.payment_method_value)).text.strip()

    # --- Mensaje al conductor ---
    def set_driver_comment(self, comment):
        self.wait_for_overlay_to_disappear()
        self._wait().until(EC.element_to_be_clickable(self.driver_comment_input)).send_keys(comment)

    def get_driver_comment(self):
        return self.driver.find_element(*self.driver_comment_input).get_attribute("value")

    # --- Manta y pañuelos ---
    def order_tissues_and_blanket(self):
        self.wait_for_overlay_to_disappear()
        self._wait().until(EC.element_to_be_clickable(self.tissues_switch)).click()

    def is_tissues_switch_on(self):
        return self._wait().until(
            lambda driver: driver.find_element(*self.tissues_checkbox).is_selected()
        )

    # --- Helados ---
    def order_ice_creams(self, count=2):
        self.wait_for_overlay_to_disappear()
        plus_btn = self._wait().until(EC.element_to_be_clickable(self.ice_cream_plus_button))
        for _ in range(count):
            plus_btn.click()

    def get_ice_cream_count(self):
        return self.driver.find_element(*self.ice_cream_count).text.strip()

    # --- Búsqueda de taxi ---
    def click_order_taxi(self):
        self.wait_for_overlay_to_disappear()
        self._wait().until(EC.element_to_be_clickable(self.order_taxi_button)).click()

    def is_order_modal_visible(self, timeout=30):
        return self._wait(timeout).until(EC.visibility_of_element_located(self.order_modal)).is_displayed()
