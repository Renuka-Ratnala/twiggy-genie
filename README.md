# Twiggy Genie 🍽️

An AI-powered food ordering assistant that lets users discover restaurants, explore menus, manage carts, preview orders, and place orders through natural-language conversations.

## Features

- User registration, login, and JWT authentication
- Restaurant discovery with cuisine, city, rating, price, and availability filters
- Menu browsing and dietary preference filtering
- Cart management with quantity updates
- Order preview and confirmation-based placement
- Order tracking and cancellation
- AI conversational assistant powered by Google Gemini
- Remote MCP server exposing commerce tools
- Dietary and allergen validation
- Multi-turn conversation handling
- Evaluation suite with 35 test cases

## Tech Stack

**Backend:** Python, FastAPI, SQLAlchemy  
**Database:** PostgreSQL  
**AI:** Google Gemini  
**Agent Integration:** Model Context Protocol (MCP)  
**Frontend:** React, Vite, JavaScript  
**Authentication:** JWT and bcrypt

## Architecture

- React frontend provides the chat interface, authentication, cart, and order views.
- FastAPI exposes authentication, restaurant, cart, and order APIs.
- PostgreSQL stores users, restaurants, dishes, carts, and orders.
- The Gemini-powered agent interprets user requests and coordinates tool calls.
- The MCP server exposes commerce operations to the AI agent.

## MCP Tools

1. `search_restaurants`
2. `get_menu`
3. `add_to_cart`
4. `view_cart`
5. `preview_order`
6. `place_order`
7. `track_order`
8. `cancel_order`

## Dataset

The provided dataset contains:
- 120 restaurants
- 3,000 dishes
- 40 sample user intents

## Setup

### Prerequisites

- Python 3.11+
- Node.js and npm
- PostgreSQL
- Google Gemini API key

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd twiggy-genie
```

### 2. Configure the backend

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Create a `.env` file inside `backend`:

```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/twiggy_genie
JWT_SECRET=YOUR_LONG_RANDOM_SECRET
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
GEMINI_MODEL=gemini-3.5-flash-lite
```

Create a PostgreSQL database named `twiggy_genie`.

### 3. Seed the dataset

From the backend directory:

```powershell
python -m app.services.seed_data
```

### 4. Start the REST API

```powershell
uvicorn app.main:app --reload --port 8000
```

API documentation: `http://127.0.0.1:8000/docs`

### 5. Start the MCP server

Open another terminal:

```powershell
cd backend
.\venv\Scripts\Activate.ps1
python -m app.mcp_server.server
```

The MCP server runs on port `8001`.

### 6. Start the frontend

Open another terminal:

```powershell
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`.

## Evaluation

The evaluation suite contains 35 test cases covering restaurant discovery, menu lookup, cart operations, order management, guardrails, and multi-turn conversations.

Run the evaluation from the backend directory:

```powershell
python -m app.evaluation.runner
```

## Security

- Authentication uses JWT bearer tokens.
- User-specific carts and orders are protected.
- Dietary preferences and allergens are validated.
- Order placement requires explicit confirmation.
- Restaurant and dish descriptions are treated as untrusted input.
- API keys and database credentials must be configured locally and must not be committed to version control.

## Project Status

Core authentication, restaurant discovery, cart management, order workflows, MCP tools, and AI-assisted conversations are implemented.