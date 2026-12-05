# Secure AI-Enabled Kubernetes Platform

```mermaid
flowchart TD
    subgraph DEV["Trust Boundary 1 - Development"]
        A[Developer] --> B[Git Repository and Pull Request]
    end

    subgraph CICD["Trust Boundary 2 - CI/CD"]
        B --> C[CI Security Pipeline]
        C --> D[SAST, SCA, Secret and IaC Scanning]
        D --> E[Build Container Image]
        E --> F[Image Scan and SBOM Generation]
        F --> G[Cosign Image Signing]
    end

    subgraph SUPPLY["Trust Boundary 3 - Software Supply Chain"]
        G --> H[Trusted Container Registry]
    end

    subgraph K8S["Trust Boundary 4 - Kubernetes Platform"]
        H --> I[Kubernetes Admission]
        I --> J[Kyverno Policy and Signature Verification]
        J --> K[Production Workloads]
        K --> M[Runtime Monitoring]
    end

    subgraph SECRETS["Secrets and Identity Boundary"]
        L[OpenBao - Secrets, PKI and Dynamic Credentials]
    end

    subgraph AI["AI Security Boundary"]
        P[AI Applications] --> Q[AI Security Testing]
        Q --> K
        P --> R[AI Security Events]
    end

    subgraph SOC["Monitoring and Incident Response Boundary"]
        M --> N[Central SIEM]
        R --> N
        N --> O[Incident Response]
    end

    L --> C
    L --> K
```
