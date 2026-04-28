# Sistema de Gerenciamento de Eventos - A314 Graus

Sistema em Python com interface gráfica Tkinter para gerenciamento de shows e festivais.

## Tecnologias utilizadas

- Python 3.10+
- Tkinter
- SQLite

## Funcionalidades

### Bandas / Artistas
- Cadastrar
- Listar
- Atualizar
- Excluir

### Locais
- Cadastrar
- Listar
- Atualizar
- Excluir

### Shows / Eventos
- Cadastrar eventos
- Atualizar eventos
- Excluir eventos
- Vincular várias bandas ao mesmo evento
- Visualizar bandas participantes de um evento

### Relatórios e Buscas
- Relatório de shows por data
- Busca por data
- Busca por local
- Exportação dos shows para CSV

## Como executar

```bash
python main.py
```

ou:

```bash
py main.py
```

## Banco de dados

O sistema usa SQLite e cria automaticamente o arquivo:

```bash
eventos_a314_graus.db
```

Esse arquivo armazena bandas, locais, eventos e o relacionamento entre eventos e bandas.
