# Deployment and security
## Hosted preview
Static Vite output in dist/ is hosted privately through Sites. Do not publish it publicly or use a child's legal name. Browser storage is not a secure account database. Parent/admin navigation is a preview of behavior, not a security boundary.

## Local full-stack foundation
Use Docker Compose (see README), or install the .NET 10 SDK and run PostgreSQL on a private interface. Set ConnectionStrings__Quest as a secret. Never commit .env; Docker Compose binds frontend to loopback.
Development DB uses EnsureCreated only for disposable testing. To prepare migrations:
```sh
dotnet tool install --global dotnet-ef --version 10.0.0
cd backend/BrainQuest.Api
# Set ConnectionStrings__Quest securely in the environment to a fresh database.
dotnet ef migrations add InitialCreate
dotnet ef migrations script --idempotent -o InitialCreate.sql
dotnet ef database update
```
Generated EF migration and snapshot are **not present** because the SDK is unavailable here. Validate compilation and migration scripts in staging before using real data.
Admin provisioning must be a restricted, audited operation; never assign administrator privileges via registration. Configure proper EmailSender/verification, secure secrets and Data Protection persistence, HTTPS/TLS, CSRF protections where cookie auth is used, CSP and safe SVG rendering, reverse proxy IP configuration, rate limits, security headers and backups. Configure GDPR-related retention/deletion/export, parental information and child notices with a formal compliance review before public launch. Provider policies and child privacy requirements are not legal certification.
