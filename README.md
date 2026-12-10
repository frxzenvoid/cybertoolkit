# Python Cyber Toolkit

A lightweight, menu-driven Python utility designed for educational purposes. This project combines basic system information, network information, secure password generation, and mathematical calculations in a simple command-line interface.

## Features

- **System Information:** Displays the operating system, OS release, machine architecture, and processor information.
- **Network Information:** Retrieves the local hostname and resolves it to an IP address.
- **Secure Password Generator:** Generates random passwords using Python's `secrets` module.
- **Calculator:** Performs basic arithmetic operations, including addition, subtraction, multiplication, and division.
- **Command-Line Interface:** Provides a simple interactive menu with input validation and error handling.

## Technologies Used

- **Python 3**
- `os` — Terminal screen management.
- `platform` — Operating system and hardware-related information.
- `socket` — Hostname and IP address resolution.
- `secrets` — Cryptographically strong random selection for password generation.
- `string` — Character sets for generated passwords.

All modules used by this project are included in Python's standard library. No additional packages are required.

## Requirements

- Python 3.10 or newer recommended.
- Windows, Linux, or macOS terminal.

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
```

Navigate to the project directory:

```bash
cd YOUR_REPOSITORY
```

Run the program:

```bash
python main.py
```

> Replace `YOUR_USERNAME` and `YOUR_REPOSITORY` with your GitHub username and repository name. If your Python file has a different name, replace `main.py` with the correct filename.

## Usage

After launching the program, select an option from the main menu:

| Option | Description |
|---|---|
| 1 | Display system information |
| 2 | Display network information |
| 3 | Generate a secure random password |
| 4 | Perform basic calculations |
| 5 | Exit the application |

Follow the on-screen prompts to use each feature.

## Security Notes

- Passwords are generated using Python's `secrets` module, which is designed for security-sensitive randomization.
- Generated passwords are displayed directly in the terminal. Avoid sharing screenshots or logs containing sensitive passwords.
- The network information feature retrieves a hostname and resolves it to an IP address. Depending on your network configuration, this may not always return the network interface's actual local IP address.
- This project does not perform network scanning, exploitation, or unauthorized access.

## Project Purpose

This project was created as an educational exercise to develop practical Python programming skills, explore standard-library modules, and build a simple command-line utility.

It is intended for learning and experimentation.

## Future Improvements

Potential improvements include:

- Add a configuration system.
- Improve input validation and error handling.
- Add unit tests.
- Organize the application into separate modules.
- Introduce logging.
- Improve cross-platform terminal handling.
- Add more system administration and defensive security utilities.

## Disclaimer

This toolkit is provided for educational purposes. Always use software responsibly and respect applicable laws and other users' privacy.

## License

No license has been specified yet. All rights are reserved by default unless a license is added to the repository.
