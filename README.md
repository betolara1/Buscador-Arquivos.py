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

- **Busca por Extensões Específicas**: Procura por arquivos com o mesmo nome que possuem duas extensões específicas definidas pelo usuário.
- **Analisar Tudo**: Opção para encontrar **quaisquer** arquivos com nomes repetidos, independentemente da extensão.
- **Filtro de Escopo (Local)**: Pode procurar nomes iguais apenas dentro da mesma pasta, ou de forma global em toda a estrutura de subpastas do diretório selecionado.
- **Exclusão Direta**: Permite excluir permanentemente arquivos duplicados ou desnecessários de forma rápida, clicando no botão de excluir diretamente na tabela de resultados.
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
   - Preencha as extensões que deseja analisar (Ex: `dxf` e `promob`) ou simplesmente marque a opção **"Analisar Tudo"**.
   - Se desejar que a correspondência de nomes ocorra somente se os arquivos estiverem na mesma pasta exata, marque **"Apenas na mesma pasta"**.
   - Clique em **🔍 Buscar Arquivos**.
   - Você verá uma tabela agrupando os arquivos pelo nome. Para apagar um arquivo indesejado, clique em **🗑 Excluir** na coluna de ação do respectivo arquivo.

## 📦 Como gerar o executável (Build)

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
