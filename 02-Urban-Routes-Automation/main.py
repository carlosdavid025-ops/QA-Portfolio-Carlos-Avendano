import data
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from helpers import retrieve_phone_code
from pages import UrbanRoutesPage


class TestUrbanRoutes:
    """Cada prueba abre un navegador nuevo y prepara por sí misma sus precondiciones,
    de modo que puede ejecutarse de forma independiente."""

    def setup_method(self):
        options = Options()
        options.set_capability('goog:loggingPrefs', {'performance': 'ALL'})
        self.driver = webdriver.Chrome(options=options)
        self.driver.maximize_window()
        self.driver.get(data.urban_routes_url)
        self.page = UrbanRoutesPage(self.driver)

    def teardown_method(self):
        self.driver.quit()

    # --- Precondiciones reutilizables (sin assertions) ---
    def _open_tariff_panel(self):
        self.page.set_route(data.address_from, data.address_to)
        self.page.click_call_taxi_button()

    def _select_comfort(self):
        self._open_tariff_panel()
        self.page.select_comfort_tariff()

    def _register_phone(self):
        self._select_comfort()
        self.page.request_phone_code(data.phone_number)
        self.page.confirm_phone_code(retrieve_phone_code(self.driver))

    def _register_card(self):
        self._register_phone()
        self.page.add_credit_card(data.card_number, data.card_code)

    # --- Pruebas ---
    def test_1_set_initial_address(self):
        self.page.set_route(data.address_from, data.address_to)
        assert self.page.get_from_address() == data.address_from
        assert self.page.get_to_address() == data.address_to

    def test_2_select_comfort_tariff(self):
        self._select_comfort()
        assert self.page.is_comfort_tariff_selected()

    def test_3_register_phone_number(self):
        self._select_comfort()
        self.page.request_phone_code(data.phone_number)
        assert self.page.get_phone_input_value() == data.phone_number
        assert self.page.is_code_input_visible()

    def test_4_add_credit_card(self):
        self._register_phone()
        self.page.add_credit_card(data.card_number, data.card_code)
        assert self.page.get_payment_method_text() == "Tarjeta"

    def test_5_confirm_security_code(self):
        self._select_comfort()
        self.page.request_phone_code(data.phone_number)
        self.page.confirm_phone_code(retrieve_phone_code(self.driver))
        assert self.page.get_phone_button_text() == data.phone_number

    def test_6_send_message_to_driver(self):
        self._select_comfort()
        self.page.set_driver_comment(data.message_for_driver)
        assert self.page.get_driver_comment() == data.message_for_driver

    def test_7_order_blanket_and_tissues(self):
        self._select_comfort()
        self.page.order_tissues_and_blanket()
        assert self.page.is_tissues_switch_on()

    def test_8_order_two_ice_creams(self):
        self._select_comfort()
        self.page.order_ice_creams(count=2)
        assert self.page.get_ice_cream_count() == "2"

    def test_9_taxi_search_modal_appears(self):
        self._register_card()
        self.page.set_driver_comment(data.message_for_driver)
        self.page.click_order_taxi()
        assert self.page.is_order_modal_visible()
