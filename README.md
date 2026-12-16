\# envcheck



A lightweight CLI validator written in Python that compares `.env` files against `.env.example` templates to catch missing keys and empty values before your app runs.



\## Setup



Requires \*\*Python 3.10+\*\*. No external runtime dependencies are required.



```bash

git clone https://github.com<your\_github\_username>/envcheck.git

cd envcheck

```



Install `pytest` to run the automated test suite:



```bash

pip install pytest

```



\## Usage



\### 1. Validate `.env` against `.env.example`



```bash

python3 envcheck.py --env sample.env --example sample.env.example

```



Example output:



```text

Validation FAILED:

MISSING (1): SECRET\_KEY

EMPTY   (1): DATABASE\_URL

EXTRA   (1): DEBUG\_MODE

```



\### 2. Enable strict mode (`--strict`)



By default, extra keys in `.env` are reported as warnings. Use `--strict` to fail if any unlisted keys exist:



```bash

python3 envcheck.py --env sample.env --example sample.env.example --strict

```



\### 3. View CLI help (`--help`)



```bash

python3 envcheck.py --help

```



\## Running Tests



Execute the test suite with `pytest`:



```bash

pytest -v

```



