# Discord Music Bot

A Python-based Discord application demonstrating the integration of a Discord bot, REST API, and relational database. The application allows Discord users to create and manage music playlists through slash commands, with playlist information stored persistently in SQLite.

## Project Overview

This project consists of three primary components:

1. **Relational Database:** SQLite database managed through SQLAlchemy. Stores Discord users, playlists, and tracks.
2. **REST API:** FastAPI backend responsible for processing requests and performing CRUD operations on the database.
3. **Discord Bot:** Python application using discord.py. Provides slash commands and communicates with the REST API using HTTPX.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12+ | Primary programming language |
| discord.py | Discord bot integration |
| FastAPI | REST API backend |
| Uvicorn | API server |
| SQLAlchemy | Database ORM |
| SQLite | Relational database |
| HTTPX | HTTP communication between bot and API |
| python-dotenv | Environment variable management |

## Project Architecture

The application follows a client-server architecture.

Discord users interact with the bot through slash commands. The bot sends HTTP requests to the FastAPI backend, which processes the requests and communicates with the SQLite database through SQLAlchemy.

**Architecture flow:**

Discord User → Discord Bot → FastAPI → SQLAlchemy → SQLite Database

Responses travel back through the same components to Discord.

## Database Design

The application uses three relational tables:

### Users
Stores Discord user information.

- `id`: Primary key
- `discord_id`: Unique Discord user identifier
- `username`: Discord username

### Playlists
Stores user-created playlists.

- `id`: Primary key
- `name`: Playlist name
- `created_at`: Creation timestamp
- `user_id`: Foreign key referencing Users

### Tracks
Stores songs associated with playlists.

- `id`: Primary key
- `title`: Song title
- `artist`: Artist name
- `url`: Song URL
- `playlist_id`: Foreign key referencing Playlists

Relationships:
- One user can own multiple playlists.
- One playlist can contain multiple tracks.
- Deleting a playlist also deletes its associated tracks.

## API Endpoints

The FastAPI backend provides the following endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API status |
| POST | `/playlists/` | Create a playlist |
| GET | `/playlists/` | Retrieve all playlists |
| GET | `/playlists/{playlist_id}` | Retrieve a specific playlist |
| PUT | `/playlists/{playlist_id}` | Update a playlist |
| DELETE | `/playlists/{playlist_id}` | Delete a playlist |
| POST | `/playlists/{playlist_id}/tracks` | Add a track |
| PUT | `/playlists/tracks/{track_id}` | Update a track |
| DELETE | `/playlists/tracks/{track_id}` | Delete a track |

Interactive API documentation is available through FastAPI Swagger UI at `/docs`.

## Discord Commands

The bot currently supports the following slash commands:

| Command | Description |
|---|---|
| `/ping` | Checks bot connectivity and latency |
| `/playlist create` | Creates a new playlist |
| `/playlist list` | Displays available playlists |
| `/playlist add` | Adds a track to a playlist |
| `/playlist rename` | Renames an existing playlist |
| `/playlist delete` | Deletes a playlist |

## Installation and Setup

### Prerequisites

- Python 3.12 or newer
- Git
- A Discord account
- A Discord application and bot created through the Discord Developer Portal

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/DiscordBot.git
cd DiscordBot
```

### 2. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

Add your Discord bot token:

```env
DISCORD_TOKEN=your_discord_bot_token
```

Never commit your actual bot token to GitHub.

### 5. Start the API server

Open a terminal in the project directory and run:

```powershell
uvicorn api.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

Swagger documentation:

`http://127.0.0.1:8000/docs`

### 6. Start the Discord bot

Open a second terminal, activate the virtual environment, and run:

```powershell
python -m bot.main
```

The bot should connect to Discord and synchronize its slash commands.

### 7. Database initialization

The SQLite database is automatically created when the API starts.

Database location:

`data/musicbot.db`

SQLAlchemy automatically creates the required tables.

## Testing

The application was tested by performing playlist operations through Discord slash commands.

Testing included:

- Creating playlists.
- Retrieving playlists.
- Adding tracks.
- Renaming playlists.
- Deleting playlists.
- Verifying database records and relationships.
- Confirming communication between the Discord bot and FastAPI backend.

FastAPI endpoints can also be tested independently through the interactive Swagger documentation.

## Current Project Scope

The completed implementation focuses on the integration of the Discord bot, REST API, and relational database.

Playlist management and database operations are functional. Actual audio streaming and music playback integration are outside the current implementation.

## Security Notes

- Discord bot credentials are stored in a local `.env` file.
- Environment files and local database files are excluded from version control.
- The API currently runs locally and does not implement production authentication or authorization.

## Author

Developed as part of Project 2.
