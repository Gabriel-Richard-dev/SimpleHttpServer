# Servidor Web Simples (Aprendizado)

Realizei o desenvolvimento de um servidor web para aprendizado e tentar melhorar minhas habilidades fora de frameworks

## O projeto

O projeto é o uso simples de socket com arquivo `routes.json` que define as rotas dinamicamente do projeto

Abro um socket e qualquer requisição é apontada para uma rota especifica, com dinamicidade.

```py
simple-http/
├── pages/               #paginas-web testes
├── parsers.py           #parsers das respostas
├── server.py            #webserver (main)
└── README.md
```

## Para rodar: 

Estando na raiz do projeto rode o comando para entrar na venv

```
source .venv/bin/activate
```

e após isso:

```bash

python server.py {porta} #caso não defina a porta irá rodar na `2026`

```

Obrigado.