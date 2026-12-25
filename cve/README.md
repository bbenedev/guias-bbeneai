# Cómo revisar si tus programas tienen fallas conocidas
- Catálogo KEV de CISA (las que ya se explotan): cisa.gov/known-exploited-vulnerabilities-catalog
- Buscar un CVE: nvd.nist.gov/vuln/search
- Dependencias de tu proyecto: `npm audit`, `pip-audit`, `osv-scanner -r .` (Google OSV)
- Linux: `sudo dnf updateinfo list --security` / `apt list --upgradable`
Prioridad: KEV > CVSS ≥ 9 > resto.

---
[Todas las guías](../README.md) · [@bbeneai](https://www.instagram.com/bbeneai/)
