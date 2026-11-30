# Utilitários de Linux e Python

Três exercícios de terminal para ler logs, conferir a integridade de arquivos e observar recursos do sistema.

| Script | Como experimentar | O que observar |
| --- | --- | --- |
| [log_parser.py](log_parser.py) | Na raiz, execute `python log_parser.py`. | Lê o exemplo `acesso.log`, conta as ocorrências do primeiro campo e ordena os IPs por frequência. |
| [HashCalculator.py](HashCalculator.py) | Execute `python HashCalculator.py .`. | Exibe o SHA-256, o tamanho e o nome de cada arquivo diretamente na pasta. |
| [System_Check.py](System_Check.py) | Instale `python -m pip install psutil==6.1.1` e execute `python System_Check.py`. | Resume CPU, memória, disco e tempo desde a inicialização. |

Para conferir um download, compare seu SHA-256 com o valor publicado por uma fonte confiável. O cálculo lê blocos de 8 KiB e requer somente permissão de leitura no arquivo.

Execute `python -m unittest` para verificar a leitura do hash e o tratamento de pastas inexistentes.
