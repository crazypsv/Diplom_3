import allure
from pages.password_recovery_page import PasswordRecoveryPage
from url import URL, RESET_PASSWORD, FORGOT_PASSWORD, LOGIN


class TestPasswordRecovery:

    @allure.title('Переход на страницу восстановления пароля по кнопке «Восстановить пароль»')
    def test_password_recovery_page(self, browser):
        recovery_page = PasswordRecoveryPage(browser)
        with allure.step('Открываем страницу авторизации'):
            recovery_page.open(f'{URL}{LOGIN}')
        with allure.step('Нажимаем на кнопку "Восстановить пароль"'):
            recovery_page.click_button_password_recovery()
        with allure.step('Проверяем, что открылась страница восстановления пароля'):
            assert recovery_page.get_current_url() == f'{URL}{FORGOT_PASSWORD}'

    @allure.title('Ввод почты и клик по кнопке «Восстановить»')
    def test_password_reset_email_submission(self, browser):
        recovery_page = PasswordRecoveryPage(browser)
        with allure.step('Открываем страницу восстановления пароля'):
            recovery_page.open(f'{URL}{FORGOT_PASSWORD}')
        with allure.step('Вводим почту'):
            recovery_page.send_keys_email_input_recovery_password()
        with allure.step('Нажимаем кнопку "Восстановить"'):
            recovery_page.click_button_recovery()
        with allure.step('Добавляем ожидание для загрузки страницы'):
            recovery_page.wait_for_page_load(f'{URL}{RESET_PASSWORD}')
        with allure.step('Проверяем, что открылась страница сброса пароля'):
            assert recovery_page.get_current_url() == f'{URL}{RESET_PASSWORD}'

    @allure.title('Клик по кнопке показать/скрыть пароль активирует поле ввода пароля')
    def test_show_activates_password_field(self, browser):
        recovery_page = PasswordRecoveryPage(browser)
        with allure.step('Открываем страницу авторизации'):
            recovery_page.open(f'{URL}{LOGIN}')
        with allure.step('Нажимаем на кнопку "Восстановить пароль"'):
            recovery_page.click_button_password_recovery()
        with allure.step('Вводим почту'):
            recovery_page.send_keys_email_input_recovery_password()
        with allure.step('Нажимаем кнопку "Восстановить"'):
            recovery_page.click_button_recovery()
        with allure.step('Добавляем ожидание для загрузки страницы'):
            recovery_page.wait_for_page_load(f'{URL}{RESET_PASSWORD}')
        with allure.step('Нажимаем на кнопку "Показать/Скрыть" пароль'):
            recovery_page.show_hide_button_click()
        with allure.step('Проверяем, что поле пароля стало активным'):
            assert 'input_status_active' in recovery_page.get_show_password().get_attribute('class')