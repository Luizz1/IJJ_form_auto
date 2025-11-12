# language: pt
Funcionalidade: Enviar formulário de contato
  Como um usuário
  Quero preencher o formulário e enviar
  Para testar o envio com sucesso

  Cenário: Preencher e enviar o formulário corretamente
    Dado que estou na página do formulário
    Quando eu preencho todos os campos obrigatórios
    E seleciono a cidade "Ilhabela"
    E marco a escolaridade "Superior"
    E clico no botão Enviar
    Então o formulário deve ser enviado com sucesso
