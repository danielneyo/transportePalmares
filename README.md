# 🚌 Transporte Palmares - Horário dos Ônibus
 
 Uma aplicação web completa e responsiva para culsulta rápida dos horários de transporte intermunicipal saindo de **Palmares - PE**
 
---

## 🔗 Links do projeto no Ar 
*🌐 **Aplicação Web (GitHub Pages):** [https://danielneyo.github.io/transportePalmares/](https://danielneyo.github.io/transportePalmares/) 
*⏩ **API REST (Render):** [https://api-transporte-palmares.orender.com](htpps://api-transporte-palmares.orender.com)

---

## 🛠️ Tecnologias Utilizadas 

## ***Backend** 
* **Python 3**
* **FastAPI** - Framework web assícrono de alta performance.
* **Uvicorn** - Servidor ASGI.
* **CORS Middleware** - Para comunicação segura entre domínios diferentes.

### **Frontend** 
* **HTML5** & **CSS3** (layout responsivo com suporte a dispositivos móveis).
*  **JavaScript (ES6+)** - Requisições assíncronas utilizando `fentch` / `async-await`.

--- 

## 📐 Arquitetura da Solução 

```text
[ Usuário no Navegador ]
          |
  GitHub Pages (HTML/JS)
          |
          | Request HTTP (GET)
  Render.com (API FastAPI em Python)
          |
 [ Retorna JSON de  Horários ]

```

Como Executar o Projeto Localmente 

Pré-requisitos 
° Python 3.10 + intalado. 
° Git instalado.

1.Clonar o repositório 

```text
git clone [https://github.com/danielneyo/transportePalmares.git](https://github.com/danielneyo/transportePalmares.git)
cd trasnportePalmares
```

2.Configurando o Backend(API)
Navegue até a pasta da API, instale as dependências e inicie o servidor local. 

# Instalar dependências 
```pip install fastapi "uvicorn[standard]"```

# Iniciar o servidor de desenvolvimento 
```uvicorn main:app --reload``` 

A API estará rodando em: ```http//127.0.0.1:8000```

3.Executando o Frontend 

Basta abrir o arquivo ```index.html``` diretamente no seu navegador ou utilizar a extensão Live Server no VS Code. 

Nota:Certifique-se de ajusta a constante ```API_URL``` no ```index.html``` para ```http://127.0.0.1:8000``` caso queira testar com a API rodando localmente.

📂 Estrutura do Repositório 
```text
transportePalmaares/
|___apipython/
|   |___main.py           # Código-fonte da API em FastAPI
|   |___requirements.txt  # Dependencias do Projeto Python 
|___index.html            # Interface do usuário (HTML/JS/CSS)
|___.gitignore            # Arquivo ignorados pelo Git 
|___README.md             # Documentação do projeto
```

👨‍🎓 Autor 
Desenvolvidor por Daniel José da Silva Neto 

