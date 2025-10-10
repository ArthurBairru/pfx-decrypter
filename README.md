
<h1 align="center">PFX Decrypter - Uma ferramenta para descriptografar certificados PFX</h1> <p align="center"> <img src="https://cdn-icons-png.flaticon.com/512/2881/2881142.png" alt="PFX Decryptor Logo" width="120px" height="120px"/> <br> <i>Este script Python é uma ferramenta para extrair certificados de arquivos PFX <br>usando uma lista de senhas, gerado um .csv detalhado ao final do processo.</i> </p><p align="center"> </p>


<br>

### Descrição

Ferramenta desenvolvida em Python para automatizar a extração de certificados de arquivos PFX protegidos por senha. O script testa múltiplas senhas contra cada arquivo PFX encontrado e, quando bem-sucedido, exporta o certificado no formato .cer e gera um relatório CSV com informações detalhadas.

Desenvolvido com foco em segurança e usabilidade, utilizando a biblioteca cryptography para manipulação segura dos certificados e criptografia.

https://img.shields.io/badge/python-3.7%252B-blue?style=flat-square
https://img.shields.io/badge/license-MIT-green?style=flat-square
https://img.shields.io/badge/status-active-success?style=flat-square

<br>

### Funcionalidades

- Conversão de Certificados Privados (.pfx) em Certificados Públicos (.cer);
- Suporte à verificação de múltiplos arquivos em lote;
- Relatório de **data de emissão**, **data de validade** e **emissor**, em arquivo .csv separado;
- Brute-force de senhas, a partir de leitura de arquivo de texto (passwords.txt);

<br>

📋 Pré-requisitos
Python 3.7 ou superior

Acesso ao terminal/linha de comando
