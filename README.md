# 🌎 Comunicador Universal

## Sobre o Projeto

O **Comunicador Universal** é um protótipo desenvolvido em Python que utiliza Inteligência Artificial para eliminar barreiras linguísticas entre pessoas que falam idiomas diferentes.

A aplicação captura a fala do usuário por meio do microfone, converte o áudio em texto, identifica automaticamente o idioma utilizado, realiza a tradução para o idioma desejado e reproduz o resultado utilizando síntese de voz.

O objetivo do projeto é demonstrar como tecnologias de Inteligência Artificial podem ser aplicadas para promover inclusão, acessibilidade e comunicação global em tempo real.

---

## Funcionalidades

* 🎤 Captura de voz pelo microfone
* 🧠 Reconhecimento automático de fala utilizando Whisper
* 🌍 Detecção automática de idioma
* 🔄 Tradução em tempo real
* 🔊 Conversão de texto para voz
* 📜 Histórico das conversas traduzidas
* 🖥️ Interface gráfica amigável
* 🌐 Suporte a múltiplos idiomas

---

## Fluxo de Funcionamento

```text
Usuário fala
      ↓
Captura de áudio
      ↓
Reconhecimento de fala (Whisper)
      ↓
Detecção automática do idioma
      ↓
Tradução automática
      ↓
Conversão para voz
      ↓
Reprodução do áudio traduzido
```

---

## Tecnologias Utilizadas

| Tecnologia      | Finalidade            |
| --------------- | --------------------- |
| Python          | Linguagem principal   |
| CustomTkinter   | Interface gráfica     |
| Whisper         | Reconhecimento de voz |
| Deep Translator | Tradução automática   |
| LangDetect      | Detecção de idioma    |
| gTTS            | Síntese de voz        |
| Pygame          | Reprodução de áudio   |
| SoundDevice     | Captura de áudio      |

---

## Requisitos

### Sistema Operacional

* Windows 10 ou superior
* Linux Ubuntu 20.04+
* macOS 12+

### Python

Versão recomendada:

```bash
Python 3.10+
```

---

## Instalação

### 1. Clonar o projeto

```bash
git clone https://github.com/seuusuario/comunicador-universal.git

cd comunicador-universal
```

### 2. Criar ambiente virtual

Windows:

```bash
python -m venv venv

venv\Scripts\activate
```

Linux/Mac:

```bash
python3 -m venv venv

source venv/bin/activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

Ou manualmente:

```bash
pip install customtkinter
pip install openai-whisper
pip install sounddevice
pip install scipy
pip install deep-translator
pip install gtts
pip install pygame
pip install langdetect
```

---

## Estrutura do Projeto

```text
comunicador_universal/
│
├── main.py
├── requirements.txt
│
├── temp/
│   └── audio.wav
│
├── output/
│   └── traducao.mp3
│
└── README.md
```

---

## Como Executar

Após instalar todas as dependências:

```bash
python main.py
```

A interface será aberta automaticamente.

---

## Como Utilizar

### Passo 1

Selecione o idioma de destino.

Exemplo:

* Inglês
* Espanhol
* Francês
* Japonês

### Passo 2

Clique em:

```text
🎤 Falar
```

### Passo 3

Fale normalmente durante a gravação.

Exemplo:

```text
Olá, tudo bem?
```

### Passo 4

A aplicação irá:

1. Capturar sua voz
2. Converter para texto
3. Identificar o idioma
4. Traduzir automaticamente
5. Reproduzir o áudio traduzido

Resultado:

```text
Hello, how are you?
```

---

## Idiomas Suportados

| Idioma    | Código |
| --------- | ------ |
| Português | pt     |
| Inglês    | en     |
| Espanhol  | es     |
| Francês   | fr     |
| Alemão    | de     |
| Italiano  | it     |
| Japonês   | ja     |
| Coreano   | ko     |
| Chinês    | zh-CN  |

---

## Exemplo de Uso

### Entrada

```text
Bom dia, gostaria de pedir informações sobre este local.
```

### Tradução

```text
Good morning, I would like information about this place.
```

### Saída

Áudio reproduzido automaticamente no idioma escolhido.

---

## Possíveis Aplicações

### Educação

Auxílio na comunicação entre alunos estrangeiros e professores.

### Turismo

Facilita a interação entre turistas e moradores locais.

### Negócios

Permite reuniões entre profissionais de diferentes nacionalidades.

### Saúde

Apoia a comunicação entre pacientes e profissionais de saúde.

### Inclusão Social

Promove acessibilidade linguística em ambientes multiculturais.

---

## Limitações Atuais

* Tradução depende de conexão com a internet.
* Captura de áudio limitada ao tempo configurado.
* Não realiza conversação bidirecional automática.
* Ainda não possui suporte para múltiplos usuários simultâneos.

---

## Melhorias Futuras

* Tradução contínua em tempo real.
* Comunicação bidirecional.
* Funcionamento totalmente offline.
* Integração com dispositivos Bluetooth.
* Armazenamento de histórico em banco de dados.
* Aplicativo mobile Android e iOS.
* Integração com óculos inteligentes e fones de ouvido.

---

## Projeto Acadêmico

Este projeto foi desenvolvido como atividade de extensão universitária com o objetivo de demonstrar aplicações práticas da Inteligência Artificial na resolução de problemas reais da sociedade, especialmente na redução de barreiras linguísticas e promoção da inclusão social.

---

## Autor

Nome: Matheus Santana

Curso: Análise e Desenvolvimento de Sistemas

Instituição: Estácio

Ano: 2026
