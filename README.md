# Cybersecurity Lab Dashboard

This repository hosts a Cybersecurity Lab website for coworkers, built to be deployed on GitHub Pages.

## Features
- A dashboard displaying a curriculum of 10 labs.
- **Lab 1 (Authentication Attacks)** is fully implemented, allowing users to practice Python scripting to brute force a simulated backend.
- **Lab 2 (Simple Worm)** is fully implemented, allowing users to practice creating self-replicating scripts.
- **Lab 3 (Cryptography & PKI)** is fully implemented, introducing RSA encryption and decryption using the Python `cryptography` library.
- Downloadable resources including the target `login.py` script, a 1000-word password dictionary (`psw1000.txt`) and a starter code script.

## Setup & Deployment
The site is purely static HTML, CSS, and Vanilla JS, meaning it requires no backend to host. It utilizes client-side SHA-256 hashing to verify flags and logins securely without exposing plain-text credentials in the source code.

### How to publish with GitHub Pages
1. Push this repo to GitHub.
2. Go to the repo → Settings → Pages.
3. Under "Build and deployment":
   - Source: Deploy from a branch
   - Branch: main, folder: / (root)
4. Save.

Your site will be available at:
https://lukepepin-uri.github.io/
