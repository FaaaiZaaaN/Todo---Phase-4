# Deployment Instructions

## Staging Environment

To deploy the application to a staging environment, follow these steps:

### Prerequisites

- Docker and Docker Compose installed
- Environment variables configured

### Steps

1. **Copy the environment file template:**
   ```bash
   cp .env.staging.example .env
   ```

2. **Update the `.env` file with your actual configuration:**
   - Set a strong `JWT_SECRET`
   - Update database credentials if needed
   - Adjust security settings as required

3. **Deploy using Docker Compose:**
   ```bash
   ./deploy-staging.sh
   ```
   
   Or manually:
   ```bash
   docker-compose -f docker-compose.staging.yml up -d --build
   ```

4. **Verify the deployment:**
   - API should be accessible at `http://localhost:8000`
   - Database should be accessible at `localhost:5432` (for admin purposes)

### Configuration Notes

- The staging environment uses PostgreSQL as the database
- Rate limiting is configured to 100 requests per minute for GET endpoints
- Security headers are enabled by default
- SSL redirection is disabled for staging (enable in production)

### Health Checks

The application includes health checks for monitoring:
- API health: `/` endpoint
- Database connectivity is checked at startup

### Scaling

To scale the API service:
```bash
docker-compose -f docker-compose.staging.yml up -d --scale api=2
```

### Cleanup

To stop and remove containers:
```bash
docker-compose -f docker-compose.staging.yml down
```

To remove volumes as well (this will delete all data):
```bash
docker-compose -f docker-compose.staging.yml down -v
```