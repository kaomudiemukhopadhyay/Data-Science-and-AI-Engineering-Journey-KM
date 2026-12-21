<div align="center">

<img src="assets/learning-path-banner.svg" alt="Data Science and AI Engineering Learning Path" width="100%">

# Security Policy and Responsible Disclosure

### Secure Learning, Responsible Engineering and Privacy Protection

**Identify · Protect · Detect · Respond · Recover**

</div>

---

[Repository Overview](README.md) · [Contributing Guidelines](CONTRIBUTING.md) · [Code of Conduct](CODE_OF_CONDUCT.md) · [Technologies](TECHNOLOGIES.md)

---

## 1. Purpose

This security policy establishes responsible practices for developing, testing, documenting and sharing educational implementations within the Data Science and AI Engineering learning path.

Security should be considered throughout the learning and engineering process rather than introduced only after implementation.

---

## 2. Repository Security Scope

This policy applies to relevant materials within the repository, including:

- Source code.
- SQL queries and database configurations.
- Datasets and data processing pipelines.
- Machine learning models and experiments.
- Language model applications.
- Retrieval-augmented generation systems.
- Context engineering and memory systems.
- AI agents and multi-agent workflows.
- APIs and application services.
- Containers and deployment configurations.
- Distributed execution infrastructure.
- Cloud and operational configurations.

The inclusion of a technology in the syllabus does not indicate that the technology has already been implemented or deployed.

---

## 3. Repository Status and Support

| Area | Support Status |
| :--- | :--- |
| Current main branch | Primary reference for ongoing learning and development |
| Historical commits | Retained for learning history; not actively maintained by default |
| Experimental implementations | Educational and subject to change |
| Third-party dependencies | Subject to their maintainers' support policies |
| Production deployment | Not guaranteed or supported by default |

This repository is primarily an educational resource.

Implementations should not be assumed to be secure, production-ready or suitable for sensitive environments without appropriate independent review.

---

## 4. Security Principles

| Principle | Application |
| :--- | :--- |
| Least privilege | Grant only the access required for a task |
| Defence in depth | Apply appropriate layers of protection |
| Secure defaults | Avoid unnecessarily permissive configurations |
| Data minimisation | Collect and retain only necessary information |
| Input validation | Validate untrusted inputs |
| Isolation | Separate users, services and environments where appropriate |
| Transparency | Document known limitations and risks |
| Accountability | Maintain appropriate records of security-relevant actions |

---

## 5. Secrets and Credential Management

Never commit real credentials or secrets to the repository.

Examples include:

- API keys.
- Database passwords.
- Cloud access credentials.
- Personal access tokens.
- SSH private keys.
- OAuth credentials.
- Authentication cookies.
- Connection strings containing credentials.
- Private certificates.

Recommended practices:

- Use environment variables or an appropriate secrets manager.
- Exclude sensitive configuration files through `.gitignore`.
- Use placeholder values in example configuration files.
- Keep development and production credentials separate.
- Avoid displaying credentials in logs, notebooks or screenshots.
- Use restricted credentials where possible.

An example configuration file should contain placeholders rather than working secrets.

If a real secret is exposed, revoke or rotate it promptly and investigate potential unauthorised use. Deleting the file from the latest commit alone is not sufficient.

---

## 6. Dataset Security and Privacy

Before using or contributing datasets:

- Verify dataset ownership and provenance.
- Review applicable licence conditions.
- Confirm permitted access and redistribution.
- Identify sensitive or personal information.
- Limit collection and retention to necessary data.
- Protect confidential datasets.
- Remove unnecessary identifiers where appropriate.
- Document privacy-related assumptions and limitations.

Do not upload confidential customer information, private conversations, credentials or restricted records without appropriate authorisation.

Pseudonymisation or removal of obvious identifiers does not automatically guarantee anonymity.

---

## 7. Secure Programming Practices

Implementations should consider:

- Input validation.
- Appropriate output encoding.
- SQL injection prevention.
- Safe file handling.
- Exception management.
- Access control.
- Authentication and authorisation.
- Secure configuration.
- Dependency management.
- Logging without sensitive information.
- Appropriate resource limits.

Security measures should be selected according to the implementation's actual risks and requirements.

---

## 8. Database Security

Database-related implementations should:

- Use parameterised queries where appropriate.
- Avoid unnecessary elevated privileges.
- Restrict database network exposure.
- Protect credentials and connection details.
- Apply suitable access controls.
- Protect sensitive records.
- Document transaction and data integrity requirements.
- Consider backup and recovery requirements.

Local development credentials should not be reused in production environments.

---

## 9. API and Application Security

API implementations should evaluate:

- Authentication requirements.
- Authorisation rules.
- Request validation.
- Appropriate rate limiting.
- Error response behaviour.
- Sensitive information exposure.
- Secure transport requirements.
- Cross-origin access configuration.
- Resource consumption limits.
- Logging and monitoring.

Public endpoints should not expose administrative operations or confidential information without appropriate protection.

---

## 10. Machine Learning and Model Security

Machine learning implementations should consider:

- Dataset poisoning risks.
- Manipulated input data.
- Model integrity.
- Untrusted model files.
- Dependency vulnerabilities.
- Privacy leakage.
- Unsafe model deserialisation.
- Unauthorized model access.
- Experimental reproducibility.

Download models and dependencies from trusted sources where possible.

Review model licences, source provenance, file formats and execution requirements before loading unfamiliar artifacts.

Do not execute untrusted model code without an appropriate review and isolation strategy.

---

## 11. Large Language Model and RAG Security

Language model applications should evaluate risks associated with:

- Direct and indirect prompt injection.
- Untrusted retrieved documents.
- Sensitive information disclosure.
- Inappropriate tool invocation.
- Misleading or unsupported generated outputs.
- Retrieval data contamination.
- Excessive token consumption.
- Unexpected model behaviour.

Treat user inputs, retrieved documents and external tool responses as untrusted data.

Apply appropriate permissions, output validation, monitoring and human oversight according to the application's risk level.

Do not assume that prompt instructions alone are sufficient to enforce security boundaries.

---

## 12. Context Engineering and Memory Security

Memory and context implementations should consider:

- User and conversation isolation.
- Access permissions.
- Memory accuracy.
- Data minimisation.
- Consent and retention requirements.
- Sensitive information filtering.
- Memory deletion and correction.
- Context injection risks.
- Secure database and cache access.

A memory system should not expose one user's information to another user.

Model-generated summaries should be evaluated for errors and should not automatically be treated as verified facts.

---

## 13. Agentic AI Security

Agent-based implementations should consider:

- Explicit tool permissions.
- Restricted access to external systems.
- Input and output validation.
- Human approval for sensitive actions.
- Execution and resource limits.
- Safe retry behaviour.
- State isolation.
- Auditable tool invocations.
- Failure handling.
- Recovery and cancellation mechanisms.

A language model should not receive unrestricted authority to execute sensitive or irreversible operations.

Use deterministic controls where appropriate rather than relying exclusively on model-generated decisions.

---

## 14. Distributed Systems Security

Distributed implementations should evaluate:

- Service-to-service authentication.
- Message integrity.
- Authorization of worker operations.
- Restricted broker and database access.
- Safe retry mechanisms.
- Idempotency.
- Lease and ownership validation.
- Checkpoint integrity.
- Separation of execution environments.
- Secure handling of artifacts.
- Recovery from failures.

Distributed services should not be exposed publicly without appropriate access controls and configuration review.

---

## 15. Cloud and Infrastructure Security

Before deploying an implementation:

- Review identity and access permissions.
- Restrict public network exposure.
- Configure appropriate security boundaries.
- Review container privileges.
- Protect configuration and infrastructure secrets.
- Review dependency and image provenance.
- Enable appropriate logging and monitoring.
- Establish resource and expenditure limits.
- Consider recovery and backup requirements.
- Remove unused infrastructure.

Cloud services and infrastructure should be selected according to actual requirements rather than unnecessary complexity.

---

## 16. Dependency and Supply Chain Security

Contributors should:

- Prefer trusted package repositories.
- Review unfamiliar dependencies.
- Record dependency versions where relevant.
- Remove unnecessary dependencies.
- Review dependency updates before adoption.
- Investigate known security advisories.
- Avoid executing untrusted installation scripts.
- Review software and model licences.

Automated dependency and security scanning may be introduced as the repository develops.

A successful automated scan does not guarantee that an implementation has no security vulnerabilities.

---

## 17. Security Testing

Select security testing methods appropriate to the implementation.

| Test Area | Objective |
| :--- | :--- |
| Input validation | Identify unexpected or invalid input handling |
| Access control | Verify authorised access boundaries |
| Secret detection | Identify accidental credential exposure |
| Dependency review | Identify known dependency risks |
| Data privacy | Evaluate unintended sensitive information exposure |
| API security | Evaluate endpoint protection and error handling |
| Model security | Review untrusted inputs and model artifacts |
| Agent permissions | Verify restrictions on tool execution |
| Configuration review | Identify unsafe or excessive permissions |

Perform testing only on systems and resources for which appropriate authorisation has been obtained.

Educational security exercises should use controlled environments and non-sensitive data.

---

## 18. Reporting Security Vulnerabilities

Security vulnerabilities should be reported privately where a suitable reporting channel is available.

If GitHub private vulnerability reporting is enabled for this repository, use the repository's security advisory reporting interface.

For instructions, refer to:

[GitHub — Configuring Private Vulnerability Reporting](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository)

If private reporting is unavailable, seek a suitable confidential reporting method before sharing sensitive technical details.

Do not publish active credentials, personal information or sensitive vulnerability details in public GitHub issues or discussions.

---

## 19. Security Report Template

A security report may include:

### Summary

A concise description of the suspected security issue.

### Affected Component

Relevant file, dependency, service or implementation.

### Affected Version

The applicable commit, release or software version.

### Description

An explanation of the observed behaviour.

### Potential Impact

Possible consequences and affected security boundaries.

### Safe Reproduction Information

Minimal steps to demonstrate the issue within an authorised, controlled environment.

### Suggested Mitigation

A proposed correction or mitigation, if known.

### Supporting Evidence

Relevant non-sensitive logs, screenshots or test results.

Redact credentials, personal information and confidential data before sharing evidence.

---

## 20. Vulnerability Management Process

When a vulnerability is identified:

1. Receive the report through an appropriate channel.
2. Review the available evidence.
3. Assess the potential impact.
4. Identify affected implementations or configurations.
5. Develop an appropriate correction or mitigation.
6. Test and validate the correction.
7. Update documentation where necessary.
8. Coordinate any appropriate disclosure.

Review and remediation depend on maintainer availability and the nature of the reported issue.

No guaranteed response or resolution timeframe is currently established.

---

## 21. Pre-Commit Security Checklist

- [ ] No credentials or API keys included.
- [ ] No confidential or sensitive datasets included.
- [ ] Relevant `.gitignore` rules reviewed.
- [ ] Configuration files contain safe example values.
- [ ] Dependencies reviewed.
- [ ] Appropriate inputs validated.
- [ ] Access permissions reviewed.
- [ ] Sensitive information excluded from logs and outputs.
- [ ] Applicable security tests performed.
- [ ] Known limitations documented.
- [ ] Applicable licences reviewed.

---

## 22. Security Resources

| Resource | Purpose |
| :--- | :--- |
| [GitHub Secret Scanning](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) | Identification of exposed secrets |
| [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) | Responsible AI risk management |
| [OWASP Gen AI Security Project](https://genai.owasp.org/) | Generative AI security guidance |
| [GitHub Private Vulnerability Reporting](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/configure-for-a-repository) | Responsible vulnerability reporting |

---

## 23. Policy Maintenance

This security policy should be reviewed as the repository evolves.

Additional security controls may be introduced when required by new implementations, infrastructure, dependencies or risk considerations.

The existence of this policy does not establish that all described controls have already been implemented.

---

<div align="center">

### Secure by Design.

### Responsible by Practice.

### Reliable Through Verification.

### Transparent About Limitations.

**What · Why · When · Where · Which · How**

</div>
