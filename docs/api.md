# API Documentation

## Auth Endpoints
- `POST /api/auth/register` - Create account
- `POST /api/auth/login` - Get JWT token
- `GET /api/auth/me` - Get current user

## Client Endpoints
- `GET /api/clients/` - List clients
- `POST /api/clients/` - Create client
- `GET /api/clients/{id}` - Get client detail

## Ingestion Endpoints
- `POST /api/ingestion/{client_id}/upload` - Upload file (multipart/form-data)

## Reconciliation Endpoints
- `POST /api/reconciliation/{client_id}/run` - Trigger recon

## Error Codes
- 400: Bad Request
- 401: Unauthorized
- 403: Forbidden
- 404: Not Found
- 500: Internal Server Error
