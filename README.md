
# Hit Counter

A simple web hit counter using Flask, Redis, and Nginx.

## Quick Start

1. Ensure Docker and Docker Compose are installed.

2. Run:
   ```bash
   docker compose up --build
   ```

3. Visit `http://localhost` to see the hit count.

2. Ensure Redis is running on your system (or configure the host in `app.py`)

3. Run the application:
   ```bash
   python app.py
   ```

4. Visit `http://localhost:8000` in your browser

## Project Structure

```
.
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── Dockerfile            # Docker image configuration
├── docker-compose.yml    # Docker Compose orchestration
└── README.md            # This file
```

## How It Works

1. **Flask Web Server**: Runs on port 8000 (mapped to 5000 via Docker Compose)
2. **Redis Cache**: Stores the hit count with key `hits`
3. **Page Route**: The `/` route increments and returns the current hit count
4. **Retry Logic**: Automatically retries Redis connection up to 5 times if temporarily unavailable

### Architecture Diagram

```
Browser (http://localhost:5000)
    ↓
Flask App (Port 8000 in container)
    ↓
Redis Cache (Port 6379)
```

## Configuration

### Docker Compose Service Mapping

- **Web Service**: Maps port 5000 (host) → 8000 (container)
- **Redis Service**: Uses Alpine Linux image for minimal footprint
- **Volume**: Mounts current directory for live code reloading during development

### Environment Variables

To modify the Flask server settings, edit `app.py`:
- `host`: Server hostname (default: 0.0.0.0)
- `port`: Server port (default: 8000)
- `debug`: Debug mode (default: True)

To change Redis connection, modify the `redis.Redis()` constructor in `app.py`.

## Docker Details

### Dockerfile

- **Base Image**: `python:3.9-slim` (lightweight Python runtime)
- **Working Directory**: `/app`
- **Process**: Installs dependencies and runs `python app.py`

### Build & Run

Build the Docker image manually:
```bash
docker build -t hit-counter .
```

Run the container:
```bash
docker run -p 5000:8000 hit-counter
```

## Troubleshooting

### Port Already in Use

If port 5000 is already in use, modify `docker-compose.yml`:
```yaml
ports:
  - "YOUR_PORT:8000"  # Change 5000 to your preferred port
```

### Redis Connection Error

If you see connection errors:
1. Ensure both services are running: `docker-compose ps`
2. Check logs: `docker-compose logs redis`
3. Verify Redis service is healthy: `docker-compose logs`

### Reset Hit Counter

Connect to the Redis container and clear the counter:
```bash
docker-compose exec redis redis-cli
> DEL hits
> EXIT
```

## Development

### Live Reload

Flask debug mode is enabled, so changes to `app.py` will automatically reload the server.

### View Logs

```bash
docker-compose logs -f web      # Flask app logs
docker-compose logs -f redis    # Redis logs
docker-compose logs -f          # All logs
```

### Stop the Application

```bash
docker-compose down
```

## Dependencies

- **Flask**: Web framework for creating the HTTP server
- **Redis**: In-memory data store for fast counter persistence
- **Python Slim**: Minimal Python runtime for smaller Docker image

## API Endpoints

- **GET `/`**: Returns the current hit count
  - Response: `Hello! This page has been viewed {count} times.\n`

## License

MIT License - Feel free to use this project for any purpose.