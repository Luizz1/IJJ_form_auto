from behave import given, when, then
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

@given('que estou na página do formulário')
def step_open_form(context):
    context.driver = webdriver.Edge()
    context.driver.get("https://formulario-contato-m8p8.onrender.com/")

@when('eu preencho todos os campos obrigatórios')
def step_fill_fields(context):
    driver = context.driver
    driver.find_element(By.NAME, "nome").send_keys("Luiz Felipe")
    driver.find_element(By.NAME, "email").send_keys("luizfelipeetec123@gmail.com")
    driver.find_element(By.NAME, "telefone").send_keys("12991596514")
    driver.find_element(By.NAME, "bairro").send_keys("Itaguassu")
    driver.find_element(By.NAME, "mensagem").send_keys("Teste concluído com sucesso")

@when('seleciono a cidade "Ilhabela"')
def step_select_city(context):
    select_element = context.driver.find_element(By.NAME, "cidade")
    select_cidade = Select(select_element)
    select_cidade.select_by_visible_text("Ilhabela")

@when('marco a escolaridade "Superior"')
def step_select_checkbox(context):
    checkbox = context.driver.find_element(By.XPATH, '//input[@name="escolaridade" and @value="Superior"]')
    if not checkbox.is_selected():
        checkbox.click()

@when('clico no botão Enviar')
def step_click_submit(context):
    botao_enviar = context.driver.find_element(By.XPATH, '//button[text()="Enviar"]')
    botao_enviar.click()

@then('o formulário deve ser enviado com sucesso')
def step_verify_submission(context):
    time.sleep(5)
    context.driver.quit()
