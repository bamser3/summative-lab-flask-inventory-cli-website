# Flask Inventory & CLI App

Simple inventory management system with a web UI and CLI interface.

## Features

* View, add, update, and delete inventory items
* Web UI for easy browsing and editing
* CLI interface to interact with the inventory via REST API
* Uses JSON for data transfer

## Requirements

* Python 3.10+
* Flask
* Requests (for CLI)

## Setup

1. **Clone the repo:**

```bash
git clone git@github.com:bamser3/summative-lab-flask-inventory-cli-website.git
cd summative-lab-flask-inventory-cli-website
```

2. **Create a virtual environment and activate it:**

```bash
python3 -m venv .venv
source .venv/bin/activate   # Linux/macOS
.venv\Scripts\activate      # Windows
```

3. **Install dependencies:**

```bash
pip install -r requirements.txt
```

4. **Run the web app:**

```bash
python app.py
```

* Visit [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser

5. **Run the CLI:**

```bash
python cli.py
```

* Follow the menu to view, add, update, or delete items

**Example CLI menu:**

```
1. View inventory
2. Add item
3. Update item
4. Delete item
5. Exit
Select: 
```
