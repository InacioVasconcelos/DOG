import webbrowser
import requests
URL_API = "https://dog.ceo/api/breeds/image/random"
TIMEOUT_SEGUNDOS = 10
def obter_imagem_cachorro():
    """Faz a requisição à API e retorna a URL da imagem, ou None em caso de erro."""
    try:   
        resposta = requests.get(URL_API, timeout=TIMEOUT_SEGUNDOS)
        resposta.raise_for_status()
        dados = resposta.json()
        if dados.get("status") != "success":
            print("A API não retornou sucesso:", dados)
            return None
        return dados["message"]
    except requests.exceptions.Timeout:
        print("Erro: a requisição demorou demais (timeout).")
    except requests.exceptions.ConnectionError:
        print("Erro: não foi possível conectar. Verifique sua internet.")
    except requests.exceptions.HTTPError as erro:
        print(f"Erro HTTP: {erro}")
    except (ValueError, KeyError):
        print("Erro: resposta da API em formato inesperado.")
    except requests.exceptions.RequestException as erro:
        print(f"Erro inesperado na requisição: {erro}")
    return None
def main():
    print("🐶 PetPix - Gerador de Doguinhos 🐶")
    url_imagem = obter_imagem_cachorro()
    if url_imagem is None:
        print("Não foi possível obter uma imagem desta vez. Tente novamente.")
        return
    print(f"URL da imagem: {url_imagem}")
    webbrowser.open(url_imagem)
if __name__ == "__main__":
    main()