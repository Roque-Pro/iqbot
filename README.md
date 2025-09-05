# IQ Option Trading Bot

Este é um bot automatizado para negociação na IQ Option, implementado em Python. O bot utiliza uma estratégia de **análise técnica** para tomar decisões de compra e venda em tempo real.

## Funcionalidades

- Conecta-se à conta da IQ Option e realiza operações de **compra** e **venda** com base em uma estratégia predefinida.
- A estratégia utiliza **médias móveis** (SMA) para determinar pontos de entrada e saída do mercado.
- O bot opera com **ativos OTC** e pode ser configurado para operar com diferentes pares de moedas.
- O intervalo de análise e a expiração das ordens podem ser ajustados conforme necessário.

## Requisitos

- **Python 3.x**
- **Bibliotecas Python**:
  - `iqoptionapi`
  - `pandas`
  - `numpy`
  - `matplotlib`
  - `talib`

Instale as dependências necessárias:

```bash
pip install iqoptionapi pandas numpy matplotlib talib
Como Usar
Clone este repositório:

bash
Copiar código
git clone https://github.com/SEU_USUARIO/SEU_REPOSITORIO.git
Configurações:

Edite o arquivo main.py com seu email e senha da IQ Option.

Defina o ativo (ex: EURUSD-OTC) e outros parâmetros como a expiração e o intervalo de análise.

Rodar o bot:

bash
Copiar código
python main.py
O bot começará a operar com base na estratégia definida e exibirá os gráficos e entradas no terminal.

Estratégia
A estratégia atual utiliza Médias Móveis Simples (SMA) para determinar pontos de entrada e saída no mercado. Os parâmetros da SMA são configurados da seguinte forma:

SMA50: Média móvel de 50 períodos.

SMA200: Média móvel de 200 períodos.

As operações de compra (Call) e venda (Put) são executadas quando certas condições da estratégia são atendidas.

Contribuição
Se você quiser contribuir para o projeto, sinta-se à vontade para abrir pull requests ou relatar problemas.

Licença
Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.

markdown
Copiar código

### Passos para Adicionar ao Seu Repositório:

1. **Crie o arquivo `README.md`** na raiz do seu repositório.
2. **Cole o conteúdo acima** no arquivo `README.md`.
3. **Faça o commit e envie para o GitHub**:

```bash
git add README.md
git commit -m "Adicionando README"
git push