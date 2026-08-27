
# Robô de Data Entry (Automação de Cadastros) 🤖⌨️

## Sobre o Projeto

Este script em **Python** é uma ferramenta de Automação Robótica de Processos (RPA) projetada para eliminar o trabalho manual de entrada de dados (Data Entry). Ele acessa sistemas web e realiza o cadastro de múltiplos usuários automaticamente em questão de segundos.

## O que o robô faz na prática?

1. Lê uma base de dados contendo as informações dos funcionários (nome, sobrenome e cargo).
2. Abre o navegador de forma autônoma e acessa o sistema de cadastro da empresa.
3. Localiza os campos exatos do formulário (via mapeamento de IDs do HTML).
4. Simula a digitação humana (`send_keys`) e o clique no botão de envio (`click`).
5. Repete o processo em loop (repetição) até zerar a fila de trabalho.

## Tecnologias Utilizadas

* **Python**
* **Selenium:** Mapeamento de elementos (`By.ID`, `By.CSS_SELECTOR`) e simulação de interações humanas.
