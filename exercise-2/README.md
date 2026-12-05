# Exercise 2 – PKI and Dynamic Database Credentials

## 1. Objective

Demonstrate certificate issuance using OpenBao PKI and temporary PostgreSQL credentials using the OpenBao database secrets engine.

All activities were performed in an isolated local Docker lab using synthetic data.

## 2. Environment

- OpenBao 2.7.3
- PostgreSQL 16
- Docker Desktop with Ubuntu WSL
- OpenSSL
- OpenBao development mode for local assessment only

## 3. Part A – PKI Concepts

- Root CA: The trusted authority at the top of the certificate hierarchy.
- Intermediate CA: A subordinate CA signed by the root CA to issue certificates.
- Leaf certificate: The certificate used by an application or service.
- Private key: Secret cryptographic material used for signing or authentication.
- CSR: Certificate Signing Request containing the public key and requested identity.
- Certificate chain: The sequence linking a leaf certificate to a trusted root CA.
- CRL/OCSP: Mechanisms used to check certificate revocation status.
- Certificate TTL: The validity period of a certificate.

A production root CA should be highly protected, ideally offline, and primarily used to sign intermediate CAs. Short-lived certificates and database credentials reduce the period in which compromised credentials can be abused.

Authentication identifies a workload to the secrets platform. Authorization determines which secrets or operations that workload is permitted to access.

## 4. Part B – OpenBao PKI Lab

- Started OpenBao locally in development mode.
- Enabled the PKI secrets engine.
- Configured the maximum PKI TTL.
- Generated an internal lab root CA named `RLogics Lab Root CA`.
- Created the role `rlogics-lab` for `lab.example.com`.
- Issued a leaf certificate for `app.lab.example.com` with a 30-second TTL.
- Inspected the certificate subject, issuer, validity dates and SAN.
- Verified the certificate using OpenSSL: `app.crt: OK`.
- Revoked the first test certificate after its private key was accidentally exposed during the lab. A replacement certificate was issued and verified.

## 5. Part C – PostgreSQL Dynamic Credentials

- Started a disposable PostgreSQL 16 container.
- Enabled the OpenBao database secrets engine.
- Created a dedicated PostgreSQL management account named `bao_mgr`.
- Configured the PostgreSQL connection in OpenBao.
- Created the database role `app-role` with a default TTL of one hour and maximum TTL of 24 hours.
- Requested temporary credentials from OpenBao.
- Verified the generated credential lease duration: 3600 seconds.
- Successfully queried the `lab_records` table using the temporary credentials.
- Revoked the lease through OpenBao.
- Confirmed that the temporary PostgreSQL role no longer existed.

## 6. Production Security Considerations

For production, I would:

- Use a protected offline root CA and dedicated intermediate CAs.
- Enable TLS for OpenBao and database connections.
- Use durable, highly available storage instead of in-memory development storage.
- Configure workload authentication and least-privilege policies.
- Enable audit logging, monitoring and alerting.
- Protect CA private keys using an HSM or an appropriate key-management system.
- Implement secure backup, recovery and rotation procedures.
- Restrict certificate roles to approved names and domains.
- Ensure applications renew or request credentials before their leases expire.
- Define fail-closed behaviour for sensitive operations when the secrets service is unavailable.

## 7. Lab Limitations

This was an isolated local assessment lab. OpenBao development mode, in-memory storage and disabled PostgreSQL TLS were used only for local testing. These settings are not suitable for production.
