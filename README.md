# CFG Context-Free Grammar and NLTK

Python networking and parsing lab examples.

## Contents

- `main.py` - demonstrates context-free grammar parsing with NLTK.
- `server_socket.py` and `client_socket.py` - basic TCP socket server/client.
- `chat_server.py` and `chat_client.py` - simple threaded chat server/client.
- `broadcast_sender.py` and `broadcast_receiver.py` - UDP broadcast example.
- `server.py` and `client.py` - Pyro4 remote object examples.

## Requirements

- Python 3.12 or newer
- Packages listed in `requirements.txt`

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run Examples

Run the NLTK parser example:

```bash
python main.py
```

Run the basic socket example in two terminals:

```bash
python server_socket.py
python client_socket.py
```

Run the chat example in separate terminals:

```bash
python chat_server.py
python chat_client.py
```

Run the UDP broadcast example in separate terminals:

```bash
python broadcast_receiver.py
python broadcast_sender.py
```

Run the Pyro4 example. Start a Pyro4 name server first, then start the app server and client:

```bash
pyro4-ns
python server.py
python client.py
```
