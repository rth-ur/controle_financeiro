#!/bin/sh
set -eu
psql --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" --set=app_password="$APP_DB_PASSWORD" <<'SQL'
CREATE ROLE fintrack_app LOGIN PASSWORD :'app_password';
REVOKE CREATE ON SCHEMA public FROM PUBLIC;
GRANT CONNECT ON DATABASE fintrack TO fintrack_app;
GRANT USAGE ON SCHEMA public TO fintrack_app;
ALTER DEFAULT PRIVILEGES FOR ROLE fintrack_admin IN SCHEMA public GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO fintrack_app;
ALTER DEFAULT PRIVILEGES FOR ROLE fintrack_admin IN SCHEMA public GRANT USAGE, SELECT ON SEQUENCES TO fintrack_app;
SQL
