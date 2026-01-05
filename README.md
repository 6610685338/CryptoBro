# CryptoBro CoinCLI - Cryptocurrency Data via CoinGecko API 🪙

## Overview 🔎
This project is a command-line application built with Python that uses CoinGecko API to fetchs Cryptocurrency Data and display for users.

## Commands 💵
- `help`  -  Show all available commands and usage.
- `list`  -  List top 50 cryptocurrencies by market cap.
- `price [COIN_ID]`  -  Show price & market data for a specific coin.
- `trending`  -  Show 15 trending cryptocurrencies. 
- `compare [COIN_ID1] [COIN_ID2]`  -  Compare two coins by price & market cap side-by-side. 
- `global`  -  Show global cryptocurrency market data.

## Setup 🛠️

1. **Clone the Repository:**
   ```sh
   git clone https://github.com/cn330/g01-68_10.git
   cd g01-68_10
   ```

2. **Create and Activate a Virtual Environment:**
   ```sh
   python -m venv .venv
   source .venv\Scripts\activate  # On Linux use `.venv/bin/activate`
   ```

3. **Install Dependencies:**
   ```sh
   pip install -r requirements.txt
   ```

4. **Use the Application:**
   - Use `python app/main.py` before typing any commands.
   - Display all commands with help.
   ```sh
   python app/main.py help
   ```

### *Using Docker* 🐳
1. **Build and Run with Docker Compose:**
   ```
   docker compose up -d
   ```

2. **Create the Alias so you can use coincli like a local app :**
    - Can now use `coincli` instead of `python app/main.py` (It will disappear as soon as you close the terminal window)
   ```
   alias coincli='docker compose exec cli python app/main.py'
   ```   

3. **Use the Application:**
    - Use `coincli` before typing any commands.
    - Display all commands with help.
        ```sh
        coincli help
        ```
    - List top 50 cryptocurrencies by market cap with list.
        ```sh
        coincli list
        ```
    - Show price & market data for a specific coin with price using COIN_ID.
        ```sh
        coincli price bitcoin
        ```
    - Show 15 trending cryptocurrencies. 
        ```
        coincli trending
        ```
    - Compare two coins by price & market cap side-by-side.
        ```
        coincli compare bitcoin rain
        ```
    - Show global cryptocurrency market data.
        ```
        coincli global
        ```

4. **Stop the container:**
    ```sh
    docker compose down
    ```


## Dependencies 🧭
- certifi==2025.11.12
- charset-normalizer==3.4.4
- click==8.3.1
- colorama==0.4.6
- idna==3.11
- markdown-it-py==4.0.0
- mdurl==0.1.2
- Pygments==2.19.2
- requests==2.32.5
- rich==14.2.0
- shellingham==1.5.4
- tabulate==0.9.0
- typer==0.20.0
- typing_extensions==4.15.0
- urllib3==2.6.1
