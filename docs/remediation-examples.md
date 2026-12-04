# Security Remediation Examples

## 1. SQL Injection – SAST

**Before:** `app/vulnerable.py` builds a SQL query using string formatting and user-controlled input.

**Risk:** An attacker may manipulate the SQL statement through the supplied input.

**After:** `app/secure.py` uses a parameterized query, separating SQL instructions from user input.

**Validation:** The custom Semgrep rule reported the vulnerable example and did not report the secure example. The parameter placeholder must match the database driver's supported syntax.

## 2. Container Running as Root

**Before:** `app/Dockerfile.vulnerable` does not specify a non-root user, so the container process runs as the image's default user (root for this base image).

**Risk:** If an application process is compromised, root privileges inside the container can increase the potential impact.

**After:** `app/Dockerfile.secure` creates a dedicated `appuser`, assigns ownership of the application file, and uses the `USER appuser` instruction.

**Validation:** This is a configuration-level remediation example. It has not yet been independently validated with a container security scan. A production image should also be tested for file permissions, required capabilities, and runtime compatibility.
