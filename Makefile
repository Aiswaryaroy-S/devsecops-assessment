
.PHONY: all semgrep trivy sbom zap sign verify

all: semgrep trivy sbom zap sign verify

semgrep:
	semgrep scan --config semgrep/rules.yml --no-git-ignore --json --output evidence/semgrep-final.json app/; status=$$?; if [ $$status -gt 1 ]; then exit $$status; fi

trivy:
	docker run --rm -v "$$(pwd):/work" aquasec/trivy:latest image --scanners vuln,secret,misconfig --format json --output /work/evidence/trivy-image.json bkimminich/juice-shop:latest
	docker run --rm -v "$$(pwd):/work" aquasec/trivy:latest image --scanners vuln,secret,misconfig --format table bkimminich/juice-shop:latest > evidence/trivy-image.txt

sbom:
	docker run --rm -v "$$(pwd):/work" aquasec/trivy:latest image --format cyclonedx --output /work/sbom/juice-shop.cdx.json bkimminich/juice-shop:latest

zap:
	docker run --rm --network devsecops-lab -v "$$(pwd):/zap/wrk/:rw" ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t http://juice-shop:3000 -J zap-report.json -r zap-report.html; status=$$?; if [ $$status -eq 2 ]; then echo "ZAP completed with warnings; continuing"; elif [ $$status -ne 0 ]; then exit $$status; fi; mv zap-report.json zap-report.html evidence/

sign:
	cosign sign-blob --key cosign/cosign.key --bundle evidence/sbom.bundle.json --signing-config evidence/local-signing-config.json sbom/juice-shop.cdx.json

verify:
	cosign verify-blob --key cosign/cosign.pub --bundle evidence/sbom.bundle.json --insecure-ignore-tlog sbom/juice-shop.cdx.json
