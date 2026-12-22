# Python, ambientes virtuais e dependências fixadas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Criar um ambiente virtual e instalar a stack fixada a partir do lock com hashes

## Pré-requisitos

[O que é o FastAPI](../what-is-fastapi/README.pt-BR.md), Git e Python 3.12. O lock é gerado para Python 3.11 ou superior; este repositório o testa com o 3.12.

## Conceitos

Um ambiente virtual é uma pasta com seus próprios pacotes Python. Ele separa os pacotes deste guia dos que o seu sistema ou outros projetos usam.

O arquivo requirements/runtime.in diz o que o guia pede: versões exatas do FastAPI, do Uvicorn e das outras bibliotecas das lições. O arquivo requirements/runtime.txt é o lock: ele lista todos os pacotes instalados, inclusive os indiretos, com versão exata e hashes SHA-256.

Com a conferência de hashes ligada, o pip recusa um arquivo cujo conteúdo não bate com o lock. Você recebe os mesmos pacotes com que o guia foi testado, e não os mais novos do dia.

## Exemplos

Baixe o repositório, crie o ambiente e ative-o no macOS ou no Linux:

```bash
git clone https://github.com/RamonRDR/fastapi-study-guide.git
cd fastapi-study-guide
python3 -m venv .venv
source .venv/bin/activate
```

Os mesmos passos no Windows PowerShell:

```powershell
git clone https://github.com/RamonRDR/fastapi-study-guide.git
cd fastapi-study-guide
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Com o ambiente ativo, os outros comandos são iguais em todos os sistemas:

```bash
python -m pip install --require-hashes --only-binary :all: -r requirements/runtime.txt
python -c "import fastapi; print(fastapi.__version__)"
```

## Resultados esperados

A instalação termina com uma linha que começa com Successfully installed e lista 34 pacotes. O último comando imprime 0.168.4. Enquanto o ambiente está ativo, a maioria dos terminais mostra (.venv) antes do prompt.

## Erros comuns

ModuleNotFoundError para fastapi: o ambiente não está ativo neste terminal, então ative-o de novo. O PowerShell se recusa a executar o Activate.ps1: pule a ativação e chame .venv/Scripts/python.exe diretamente no lugar de python. Um erro sobre hashes: não remova a opção; confira se está usando o lock deste repositório. No matching distribution: talvez não exista pacote pronto para a sua versão do Python ou plataforma, então confira se python --version mostra 3.12.

## Segurança

Os hashes protegem contra um arquivo trocado depois que o lock foi feito. Eles não provam que um pacote está livre de bugs ou de código malicioso, então instale só o que você decidiu confiar. A pasta .venv fica fora do Git.

## Atividade guiada

Ative o ambiente e rode python -m pip list. Encontre o FastAPI, o Starlette e o Pydantic e compare as versões com requirements/runtime.txt. Quais dois dos três não aparecem em requirements/runtime.in, e por que são instalados mesmo assim?

## Resumo

Crie um ambiente virtual, ative-o e instale o lock com conferência de hashes para trabalhar com as mesmas versões do guia.

## Navegação

[Guia](../../../docs/localized/README.pt-BR.md) · [Anterior: O que é o FastAPI](../what-is-fastapi/README.pt-BR.md) · [Próxima: ASGI e o servidor Uvicorn](../asgi-and-uvicorn/README.pt-BR.md)
