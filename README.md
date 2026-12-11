# Organizador Automático de Arquivos por Pasta (Python CLI)

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

Ferramenta de linha de comando (CLI) em **Python puro** (`pathlib`, `shutil` e `sys`) que organiza automaticamente os arquivos de uma pasta em subpastas por categoria e exibe um relatório detalhado no terminal ao final da execução.

## Funcionalidades

- **Escolha flexível da pasta alvo:** Permite informar o caminho de qualquer pasta (ex.: `Downloads`) ou apenas pressionar `ENTER` para usar a pasta onde o script ou o executável `.exe` está localizado.
- **Categorização automática por extensão:** Cria subpastas apenas conforme necessário e classifica os arquivos em:
  - **Imagens:** `.jpg`, `.jpeg`, `.png`, `.gif`, `.webp`, `.bmp`, `.svg`, `.ico`
  - **Documentos:** `.pdf`, `.doc`, `.docx`, `.txt`, `.rtf`, `.odt`, `.ppt`, `.pptx`, `.md`
  - **Planilhas:** `.xls`, `.xlsx`, `.csv`, `.ods`
  - **Instaladores:** `.exe`, `.msi`, `.dmg`, `.pkg`, `.deb`, `.rpm`, `.apk`
  - **Compactados:** `.zip`, `.rar`, `.7z`, `.tar`, `.gz`
  - **Outros:** Qualquer extensão que não esteja nos grupos acima.
- **Proteção contra movimentações indevidas:** Ignora subpastas já existentes e impede que o próprio script ou `.exe` em execução seja movido.
- **Evita sobrescrita de arquivos:** Se já existir um arquivo com o mesmo nome na subpasta de destino, renomeia automaticamente para `nome (1).ext`, `nome (2).ext` e assim por diante.
- **Relatório completo no terminal:** Mostra cada arquivo movido (indicando quando houve renomeação por conflito), o total por categoria, o total geral movido e eventuais erros de permissão/acesso.

## Estrutura do projeto

```text
organizador-de-arquivos/
├── src/
│   └── organizador.py
├── .gitignore
├── LICENSE
└── README.md
```

## Como executar

### Opção 1: Executável pronto para Windows (`.zip` na Release)

1. Acesse a aba **[Releases](../../releases)** deste repositório e baixe o arquivo `.zip` da versão mais recente.
2. Extraia o `.zip` para uma pasta no seu computador.
3. Execute `organizador-de-arquivos.exe` (pelo Prompt de Comando ou com duplo clique) e escolha a opção `1`.

### Opção 2: Rodando pelo código-fonte (Python 3)

1. Clone o repositório e acesse a pasta do projeto:
   ```bash
   git clone [https://github.com/David-Andrius/organizador-de-arquivos.git](https://github.com/David-Andrius/organizador-de-arquivos.git)
   cd organizador-de-arquivos
   ```
2. Execute o script:
   ```bash
   python src/organizador.py
   ```

## Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.
