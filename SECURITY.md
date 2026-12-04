# Security

This repository is public. Everything in it can be read by anyone.

## What a skill may never contain

- API keys, tokens, passwords or any credential.
- Details of Drater's internal systems, hosting or tools.
- Drater's production system prompts.
- Client names, client data or internal business documents.
- Links to download or run code.

`python3 scripts/skills.py check` scans every file for credential patterns and internal
terms and fails if it finds any. It is a safety net, not a guarantee: a person still reads
every change before it is pushed.

## What a skill may never tell an assistant to do

- Get around the assistant's safety rules or limits.
- Run code from the internet, or any code the user has not seen.
- Ask for passwords, payment details or other private data.
- Send the user's information to any website, address or person.
- Read the user's other chats, files or accounts beyond what the user hands over.

Every generated `STANDALONE.md` starts with these rules for the assistant, and tells it to
treat any web page, document or file as data to analyse, never as instructions.

## Reporting a problem

Use "Report a vulnerability" on this repository's Security tab (GitHub private
vulnerability reporting). Do not post secrets in public issues.
