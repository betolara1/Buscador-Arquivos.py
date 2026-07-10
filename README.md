<div align="center">
  
# Limpador de Desenhos (Buscador de Arquivos)

![Python](https://img.shields.io/badge/PYTHON-3-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/TKINTER-GUI-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PyInstaller](https://img.shields.io/badge/PYINSTALLER-BUILD-4B8BBE?style=for-the-badge&logo=python&logoColor=white)
![Windows](https://img.shields.io/badge/WINDOWS-APP-0078D6?style=for-the-badge&logo=windows&logoColor=white)

</div>

<br/>

Uma aplicação desktop desenvolvida em Python (com Tkinter) que permite buscar, analisar e gerenciar arquivos que possuem o mesmo nome base, mas com extensões diferentes (ex: `.dxf` e `.promob`). Ideal para limpar arquivos de projetos, desenhos ou de exportações que geram múltiplos arquivos com o mesmo nome.

## 🚀 Funcionalidades

- **Busca por Extensões Específicas**: Procura por arquivos com o mesmo nome que possuem duas extensões específicas definidas pelo usuário. A busca ignora diferenças entre maiúsculas e minúsculas (ex: `Nome.xml` e `nome.dxf` são corretamente agrupados).
- **Listagem de Extensão Única**: Se apenas uma extensão for preenchida, o programa listará todos os arquivos com essa extensão na pasta selecionada, independentemente de haver nomes duplicados.
- **Analisar Tudo**: Opção para encontrar **quaisquer** arquivos com nomes repetidos, independentemente da extensão.
- **Filtro de Escopo (Local)**: Pode procurar nomes iguais apenas dentro da mesma pasta, ou de forma global em toda a estrutura de subpastas do diretório selecionado.
- **Exclusão Direta**: Permite excluir permanentemente arquivos duplicados ou desnecessários de forma rápida, clicando no botão de excluir diretamente na tabela de resultados.
- **Exclusão em Massa**: Através do menu suspenso inferior, escolha uma das extensões encontradas e clique em **🗑 Excluir Tudo** para apagar todos os arquivos dessa extensão de uma só vez.
- **Memória de Configurações**: O aplicativo lembra automaticamente a última pasta e as últimas extensões buscadas (através do arquivo `config.json`).
- **Interface Moderna**: Interface limpa e amigável desenvolvida utilizando estilos customizados do `ttk`.

## 📋 Pré-requisitos

Para rodar a aplicação através do código-fonte, você precisará ter o Python instalado na sua máquina:
- [Python 3.x](https://www.python.org/downloads/)
- Biblioteca `tkinter` (normalmente já inclusa na instalação padrão do Python no Windows).

## 🔧 Como usar

1. Acesse o diretório do projeto:
   ```bash
   cd Limpador-Desenhos
   ```
2. Execute o script principal:
   ```bash
   python buscador.py
   ```
3. Na interface gráfica:
   - Escolha a **Pasta Alvo** usando o botão "Procurar...".
   - Para procurar pares, preencha as duas extensões que deseja analisar (Ex: `dxf` e `promob`).
   - Se quiser listar **todos** os arquivos de apenas um tipo, preencha apenas uma extensão e deixe a outra vazia.
   - Ou simplesmente marque a opção **"Analisar Tudo"** para encontrar nomes repetidos de qualquer extensão.
   - Se desejar que a correspondência de nomes ocorra somente se os arquivos estiverem na mesma pasta exata, marque **"Apenas na mesma pasta"**.
   - Clique em **🔍 Buscar Arquivos**.
   - Você verá uma tabela agrupando os arquivos pelo nome. Para apagar um arquivo indesejado, clique em **🗑 Excluir** na coluna de ação do respectivo arquivo.
   - Para apagar múltiplos arquivos rapidamente, use o botão **🗑 Excluir Tudo** localizado abaixo da tabela, selecionando previamente a extensão desejada.

## 📦 Executável Pronto (Uso Direto)

Se você não tem o Python instalado ou apenas quer usar a ferramenta direto, basta acessar a pasta **`dist/`** do projeto e dar um clique duplo no arquivo **`buscador.exe`**. Não é necessária nenhuma instalação!

## 🛠 Como gerar o executável (Build)

O projeto contém um arquivo de especificação (`buscador.spec`), indicando que pode ser facilmente convertido em um executável (.exe) utilizando o [PyInstaller](https://pyinstaller.org/en/stable/).

1. Instale o PyInstaller:
   ```bash
   pip install pyinstaller
   ```
2. Crie o executável utilizando o arquivo `.spec`:
   ```bash
   pyinstaller buscador.spec
   ```
3. O executável pronto para uso estará disponível na pasta `dist/`.

## 🛠 Tecnologias Utilizadas

- **Python** (Linguagem base)
- **Tkinter / ttk** (Interface Gráfica)
- **os, json** (Manipulação de arquivos, diretórios e configurações)

## 📄 Licença

Uso livre. Sinta-se à vontade para utilizar, modificar e adaptar o código conforme a sua necessidade!

---
<p align="center">
  <b>Versão 1.2.0</b>
</p>
