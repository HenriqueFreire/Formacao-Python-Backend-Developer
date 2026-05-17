# Gerenciando dependências com Pipenv

O **Pipenv** é uma ferramenta que visa trazer o melhor de todos os mundos de empacotamento (bundler, composer, npm, cargo, etc.) para o ecossistema Python. Ele combina o gerenciamento de pacotes (`pip`) e o gerenciamento de ambientes virtuais (`virtualenv`) em uma única ferramenta.

## Por que usar o Pipenv?

Tradicionalmente, desenvolvedores Python usam o `requirements.txt` para dependências e o `venv` para isolamento. O Pipenv resolve vários problemas dessa abordagem:

- **Pipfile e Pipfile.lock:** Substituem o `requirements.txt`. O `Pipfile` é mais legível e permite separar dependências de desenvolvimento de dependências de produção. O `Pipfile.lock` garante **builds determinísticos**, travando as versões exatas de todas as dependências e sub-dependências.
- **Gerenciamento Automático de Venv:** O Pipenv cria e gerencia automaticamente o ambiente virtual para o seu projeto.
- **Segurança:** Utiliza hashes para verificar a integridade dos pacotes instalados.
- **Gráfico de Dependências:** Facilita a visualização de quais pacotes dependem de quais.

---

## Comandos Principais

### 1. Instalação e Configuração
Para começar um novo projeto ou instalar dependências:
```bash
pipenv install
```
Se o projeto já tiver um `Pipfile`, ele instalará o que for necessário. Se não, ele criará os arquivos e o ambiente virtual.

### 2. Instalar um Pacote
```bash
pipenv install nome_do_pacote
```

### 3. Instalar Dependências de Desenvolvimento
Útil para bibliotecas de testes ou linters que não devem ir para produção:
```bash
pipenv install pytest --dev
```

### 4. Ativar o Ambiente Virtual
Para rodar comandos dentro do ambiente isolado:
```bash
pipenv shell
```
Ou rodar um comando diretamente:
```bash
pipenv run python script.py
```

### 5. Verificar Vulnerabilidades
O Pipenv possui uma verificação de segurança integrada:
```bash
pipenv check
```

### 6. Ver o Gráfico de Dependências
```bash
pipenv graph
```

---

## Conclusão
O Pipenv simplifica o workflow de desenvolvimento ao automatizar a criação de ambientes e garantir que todos os colaboradores do projeto estejam usando exatamente as mesmas versões das bibliotecas, evitando o clássico "na minha máquina funciona".
