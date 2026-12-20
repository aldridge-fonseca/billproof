# Security policy

## Reporting a vulnerability

Please do not open a public issue for a security vulnerability. Use GitHub's private vulnerability reporting for this repository if it is enabled; otherwise contact the maintainer privately through [the repository owner's GitHub profile](https://github.com/aldridge-fonseca).

Include:

- the affected commit or release,
- the component and reproduction steps,
- the impact and any required credentials or configuration,
- whether patient, payer, or credential data may be exposed.

Do not include secrets, real patient paperwork, or personal health information in a report.

## Scope

The default branch is the supported version. BillProof is a research/demo application rather than a hosted service. Security reports about the application code, demo server, document-processing pipeline, credential handling, and repository contents are welcome.

## Credential and data handling

- `.env` files and API keys must never be committed.
- `.env.example` documents variable names only and must not contain filled credentials.
- Demo fixtures must not contain real patient or subscriber data.
- Live mode can call third-party APIs. Review those services' security and data-use terms before uploading documents.

## Disclosure

Please give the maintainers reasonable time to investigate and fix a confirmed vulnerability before public disclosure.
