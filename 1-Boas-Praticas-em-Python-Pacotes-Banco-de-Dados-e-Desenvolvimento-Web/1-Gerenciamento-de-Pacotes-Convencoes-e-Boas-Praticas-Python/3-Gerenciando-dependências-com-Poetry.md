# Gerenciando dependências com Poetry

O **Poetry** é uma ferramenta moderna para gerenciamento de dependências e empacotamento em Python. Ele resolve problemas complexos de resolução de dependências e simplifica o processo de criar, buildar e publicar pacotes no PyPI.

## Por que usar o Poetry?

O Poetry se destaca por seguir as PEPs (Python Enhancement Proposals) mais recentes, como a **PEP 517** e a **PEP 518**, utilizando um único arquivo central para toda a configuração do projeto.

- **pyproject.toml:** Substitui o `setup.py`, `requirements.txt`, `setup.cfg`, `MANIFEST.in` e outros arquivos de configuração. Tudo fica concentrado em um só lugar.
- **Resolução de Dependências Determinística:** O Poetry possui um resolvedor de dependências extremamente robusto que garante que todas as sub-dependências sejam compatíveis entre si.
- **poetry.lock:** Assim como o Pipenv, ele gera um arquivo de trava para garantir que o ambiente seja idêntico em qualquer máquina.
- **Facilidade para Publicação:** Com um simples comando, você pode preparar seu pacote e enviá-lo para o PyPI.

---

## Comandos Principais

### 1. Iniciar um Novo Projeto
Cria a estrutura de pastas e o arquivo `pyproject.toml`:
```bash
poetry new nome-do-projeto
```
Ou, em um projeto já existente:
```bash
poetry init
```

### 2. Adicionar Dependências
O Poetry instala o pacote e atualiza o `pyproject.toml` automaticamente:
```bash
poetry add nome_do_pacote
```

### 3. Adicionar Dependências de Desenvolvimento
Utiliza grupos de dependências (funcionalidade moderna):
```bash
poetry add pytest --group dev
```

### 4. Instalar Dependências do Projeto
Lê o arquivo `pyproject.toml` (ou `poetry.lock` se existir) e sincroniza o ambiente:
```bash
poetry install
```

### 5. Executar Comandos no Ambiente Virtual
Para rodar um script:
```bash
poetry run python script.py
```
Para ativar o shell do ambiente:
```bash
poetry shell
```

### 6. Build e Publicação
Para gerar os arquivos de distribuição (`.tar.gz` e `.whl`):
```bash
poetry build
```
Para publicar no PyPI:
```bash
poetry publish
```

---

## Conclusão
O Poetry é atualmente uma das ferramentas mais recomendadas para projetos Python profissionais. Sua abordagem baseada no `pyproject.toml` torna a gestão do ciclo de vida do software muito mais limpa e organizada, desde o desenvolvimento inicial até a distribuição final.
