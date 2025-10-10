
<h1 align="center">PFX Decrypter - Uma ferramenta para descriptografar certificados PFX</h1> <p align="center"><br><br></b> <img src="https://cdn-icons-png.flaticon.com/512/2881/2881142.png" alt="PFX Decryptor Logo" width="120px" height="120px"/> <br> <i>Este script Python é uma ferramenta para extrair certificados de arquivos PFX <br>usando uma lista de senhas, gerado um .csv detalhado ao final do processo.</i> </p><p align="center"> </p>


<br>

## Descrição

Ferramenta desenvolvida em Python para automatizar a extração de certificados de arquivos PFX protegidos por senha. O script testa múltiplas senhas contra cada arquivo PFX encontrado e, quando bem-sucedido, exporta o certificado no formato .cer e gera um relatório CSV com informações detalhadas.

Desenvolvido com foco em segurança e usabilidade, utilizando a biblioteca cryptography para manipulação segura dos certificados e criptografia.

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)

<br>

## Funcionalidades

- Conversão de Certificados Privados (.pfx) em Certificados Públicos (.cer);
- Suporte à verificação de múltiplos arquivos em lote;
- Relatório de **data de emissão**, **data de validade** e **emissor**, em arquivo .csv separado;
- Brute-force de senhas, a partir de leitura de arquivo de texto (passwords.txt);

<br>

## Instalação e Utilização

#### Passo 0 (Opcional): Testar com Arquivo .pfx de Exemplo:

```python
# 1. Criar chave privada, usando openssl (baixe o instalador em https://slproweb.com/products/Win32OpenSSL.html; posteriormente, adicione o executável ao PATH de sua máquina)
openssl genrsa -out test.key 2048

# 2. Criar certificado autoassinado
openssl req -new -x509 -key test.key -out test.crt -days 365 -subj "/CN=Certificado de Teste"

# 3. Criar arquivo PFX protegido por senha
openssl pkcs12 -export -out private/test.pfx -inkey test.key -in test.crt -password pass:test123

```

#### Passo 1: Clonar o Projeto

```bash
git clone https://github.com/ArthurBairru/pfx-decrypter.git
```

#### Passo 2: Configurar Ambiente Virtual

```python
# Criação Ambiente Virtual
python -m venv .venv

# Ativar (Windows)
.venv\Scripts\activate

# Ativar (Linux/Mac)
source .venv/bin/activate
```

#### Passo 3: Instalar Dependências

```
pip install -r requirements.txt
```

#### Passo 4: Preparar Arquivos Necessários

- Preencher arquivo passwords.txt com senhas separadas por vírgulas
- Colocar arquivos PFX na pasta private/


#### Passo 5: Executar o Script

```
python main.py
```

#### Passo 6: Verificar Resultados

- Os Certificados serão extraídos na pasta public/
- O Relatório detalhado será produzido na raiz do projeto, sob o nome certificates_report.csv


