# Application Configuration

## Startup

Run the application from the repository root:

```sh
python app.py
```

The Flask application is available at `http://127.0.0.1:5000` by default. This application uses Flask's built-in development server, which is not intended for public production deployment.

For a normal development command:

```sh
FLASK_DEBUG=false python app.py
```

On Windows PowerShell:

```powershell
$env:FLASK_DEBUG="false"
python app.py
```

## Debug mode

Debug mode is disabled by default. Enable it only for local development by setting `FLASK_DEBUG=true` before starting the application:

```powershell
$env:FLASK_DEBUG="true"
python app.py
Remove-Item Env:FLASK_DEBUG
```

Boolean values accepted as enabled are `1`, `true`, `yes`, and `on`, matched case-insensitively. False-like values such as `0`, `false`, `no`, and `off` disable debug mode. Missing or unrecognized values default to disabled.

Automated tests use Flask's test client and do not enable debug mode unless explicitly testing configuration parsing.

## Repository commands

Run the complete automated suite with:

```sh
python -m unittest discover -s tests -v
```

Run optional data scripts through the `scripts` package:

```sh
python -m scripts.predict_match
python -m scripts.diagnose_api
```

Install the web and testing dependencies with `requirements.txt`. Database and
data engineering dependencies are optional and listed in `requirements-data.txt`:

```sh
python -m pip install -r requirements-data.txt
```

## Environment variables

`.env.example` contains placeholder-only configuration. The Flask prediction application does not require database credentials. The optional `DB_*` values are relevant only to database ingestion scripts and must not contain real credentials in a tracked file.

Do not create or commit a real `.env` file. Environment files matching `.env*` are excluded by `.gitignore`, except `.env.example`, which remains trackable.

## CORS policy

The frontend and API are both served from the same Flask origin, so global CORS support is not enabled. No wildcard or unrestricted CORS policy is configured. Browser cross-origin requests are therefore not granted permissions by the application.

CORS is not an authentication or authorization mechanism. If a separate trusted frontend is introduced later, configure an explicit origin allowlist for that deployment rather than enabling a wildcard.

## Security measures

- Flask debug mode is disabled unless `FLASK_DEBUG` explicitly enables it.
- Static resources are served only through Flask's configured `/static` route.
- Dynamic team names and prediction values are inserted with `textContent` and explicit DOM elements instead of HTML-injection sinks.
- API validation retains its structured JSON error contract.
- The following lightweight response headers are set:
  - `X-Content-Type-Options: nosniff`
  - `Referrer-Policy: no-referrer`
  - `X-Frame-Options: DENY`

No HSTS header is enabled because the local application is served over HTTP.

## Secret management

Real credentials must be supplied through local environment configuration or deployment secret management outside source control. This repository does not require PostgreSQL credentials for normal application operation. Database credentials must not be logged or included in API responses.

## Production deployment considerations

Deploy the application behind a maintained WSGI server and an HTTPS reverse proxy. Configure deployment-specific debug settings explicitly, keep them disabled, and restrict hosts and origins to the intended service domains. A production deployment should define an appropriate secret key and logging policy if Flask sessions or deployment-specific features are later added.

## Remaining security limitations

This repository establishes an application-level baseline, not a comprehensive production security audit. In particular:

- Static inspection of JavaScript cannot prove browser-wide XSS resistance.
- A restrictive Content Security Policy is deferred until inline scripts, styles, external resources, and video behavior are reviewed across all deployment targets.
- Authentication, authorization, rate limiting, and infrastructure protections are outside the current scope.
- Flask-CORS is not declared because the application uses same-origin communication.
