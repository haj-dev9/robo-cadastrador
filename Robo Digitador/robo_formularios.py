import sys
sys.stdout.reconfigure(encoding='utf-8')
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

print("Iniciando o robô de cadastro...")

# 1. Os dados do cliente (na vida real, isso viria de uma planilha lida com Pandas)
funcionarios = [
    {"nome": "Couto", "sobrenome": "Engenheiro", "cargo": "Desenvolvedor Automação"},
    {"nome": "Henrique", "sobrenome": "Bravin", "cargo": "Cientista de Dados"},
    {"nome": "Rodrigo", "sobrenome": "Soares", "cargo": "Criptógrafo"}
]

# 2. Abrindo o navegador
navegador = webdriver.Chrome()
navegador.maximize_window()

# 3. O Loop de Cadastro
for pessoa in funcionarios:
    print(f"Cadastrando: {pessoa['nome']} {pessoa['sobrenome']}...")
    
    # Acessa a página do formulário
    navegador.get("https://formy-project.herokuapp.com/form")
    time.sleep(2) # Pausa dramática para o site carregar
    
    # Preenche o Nome (busca pelo ID do campo HTML)
    campo_nome = navegador.find_element(By.ID, "first-name")
    campo_nome.send_keys(pessoa["nome"])
    
    # Preenche o Sobrenome
    campo_sobrenome = navegador.find_element(By.ID, "last-name")
    campo_sobrenome.send_keys(pessoa["sobrenome"])
    
    # Preenche o Cargo
    campo_cargo = navegador.find_element(By.ID, "job-title")
    campo_cargo.send_keys(pessoa["cargo"])
    
    time.sleep(1) # Pausa rápida apenas para você conseguir ver o preenchimento
    
    # Clica no botão de enviar (usando as classes visuais do botão)
    botao_enviar = navegador.find_element(By.CSS_SELECTOR, ".btn.btn-lg.btn-primary")
    botao_enviar.click()
    
    print("Sucesso! Partindo para o próximo...")
    time.sleep(1)

# 4. Finaliza a operação
print("Todos os cadastros foram concluídos!")
navegador.quit()