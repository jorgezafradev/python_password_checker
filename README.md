# Password Strength Checker

A Python application that checks whether a password has been exposed in known data breaches using the **Have I Been Pwned (PWNED) Passwords API**.

## Features

- Check if a password has been compromised.
- Uses the PWNED Passwords API.
- Protects user privacy with the k-Anonymity model.
- Organized using a **Model-Service** architecture.
- Simple and easy to extend.

## Technologies

- Python 3
- Requests
- hashlib
- Have I Been Pwned API

## Project Structure

```text
src/
├── models/
├── services/
├── main.py
```

## How It Works

1. The password is hashed using SHA-1.
2. Only the first five characters of the hash are sent to the API.
3. The API returns matching hash suffixes.
4. The application checks locally if the password has been found in a data breach.

Your password is **never sent** to the API.

## Architecture

- **Models**: Represent application data.
- **Services**: Handle the business logic and API communication.
