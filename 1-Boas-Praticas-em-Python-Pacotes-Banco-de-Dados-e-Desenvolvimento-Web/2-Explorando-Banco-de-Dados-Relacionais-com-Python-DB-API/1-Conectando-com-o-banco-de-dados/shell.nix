{ pkgs ? import <nixpkgs> {} }:

pkgs.mkShell {
  buildInputs = [
    pkgs.python312
    pkgs.pipenv
    pkgs.sqlite
  ];

  shellHook = ''
    echo "Ambiente de desenvolvimento Python 3.12 + SQLite + Pipenv carregado!"
    
    # Garante que o venv seja criado dentro da pasta do projeto (.venv)
    export PIPENV_VENV_IN_PROJECT=1
    
    # Verifica se o ambiente virtual existe, se não, instala
    if [ ! -d ".venv" ]; then
      echo "Ambiente virtual não encontrado. Configurando com Pipenv (Python 3.12)..."
      pipenv install --python 3.12
    fi

    echo "---"
    echo "Dica: Use 'pipenv shell' para entrar no ambiente virtual ou 'pipenv run python main.py' para executar o script."
    echo "---"
  '';
}
