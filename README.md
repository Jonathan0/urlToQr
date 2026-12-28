# URL to QR Code Generator

A simple Python application that converts a URL into a QR code image. It supports both local execution and automated QR code generation through GitHub Actions.

## Features

- Convert any HTTP or HTTPS URL into a QR code.
- Generate high-quality QR code images using Python.
- Use high error correction for improved QR code readability.
- Save generated QR codes as PNG images.
- Generate QR codes directly from GitHub Actions without installing Python locally.
- Download generated QR code images as GitHub Actions artifacts.
- Automate project releases using Release Please.

## Project Structure

```text
.
├── main.py
├── requirements.txt
├── output/
│   └── qr_code.png
├── .github/
│   └── workflows/
│       ├── run-python.yml
│       └── release-please.yml
└── README.md
```

## Requirements

- Python 3.12 or later
- pip
- Git (optional, for cloning the repository)

## Installation

Clone the repository:

```bash
git clone https://github.com/<YOUR_USERNAME>/<YOUR_REPOSITORY>.git

cd <YOUR_REPOSITORY>
```

Install the required dependencies:

```bash
python3 -m pip install -r requirements.txt
```

## Generate a QR Code Locally

Set the URL using the `QR_URL` environment variable.

**macOS / Linux:**

```bash
export QR_URL="https://www.example.com"
python3 main.py
```

**Windows PowerShell:**

```powershell
$env:QR_URL = "https://www.example.com"
python main.py
```

The generated QR code image will be saved to:

```text
output/qr_code.png
```

The application validates the input URL and accepts HTTP and HTTPS addresses.

## Generate a QR Code Using GitHub Actions

This project includes a GitHub Actions workflow that allows you to generate QR codes directly from your GitHub repository.

### Workflow: Generate QR Code

**Workflow file:** `.github/workflows/run-python.yml`

**Trigger:** Manual execution (`workflow_dispatch`).

The workflow accepts one required input:

| Input | Description | Required |
|---|---|---|
| `url` | URL to convert into a QR code | Yes |

### How to Run

1. Open your GitHub repository.
2. Navigate to the **Actions** tab.
3. Select **Generate QR Code**.
4. Click **Run workflow**.
5. Enter the URL you want to convert.
6. Click **Run workflow** to start the job.

### Workflow Execution Steps

The workflow automatically:

1. Checks out the repository.
2. Sets up Python 3.12.
3. Installs dependencies from `requirements.txt`.
4. Executes `main.py` using the supplied URL.
5. Uploads the generated QR code as a workflow artifact.

### Generated Output

The QR code image is saved as:

```text
output/qr_code.png
```

The workflow uploads the image using the artifact name:

```text
generated-qr-code
```

**Download instructions:**

1. Open the completed GitHub Actions workflow run.
2. Navigate to the Artifacts section.
3. Download `generated-qr-code`.
4. Extract the downloaded ZIP file to access `qr_code.png`.

Artifacts are retained for 7 days.

## Automated GitHub Releases

This repository also uses [Release Please](https://github.com/googleapis/release-please) to automate version management and GitHub releases.

**Workflow file:** `.github/workflows/release-please.yml`

**Trigger:** Push to the `main` branch.

### How Release Please Works

Release Please monitors commits pushed to `main` and analyzes Conventional Commit messages.

It automatically creates or updates a Release PR containing:

- Updated project version.
- Generated CHANGELOG.md.
- Release notes.

Once the Release PR is reviewed and merged, Release Please creates the corresponding GitHub Release and version tag.

### Conventional Commit Examples

Use the following commit message conventions:

| Commit Type | Example | Release Impact |
|---|---|---|
| `feat:` | `feat: add QR code customization` | Minor |
| `fix:` | `fix: correct QR code output path` | Patch |
| `feat!:` | `feat!: change QR generation interface` | Major |
| `docs:` | `docs: update README` | No release by default |
| `chore:` | `chore: update dependencies` | No release by default |

### Release Process

1. Push commits to `main`.
2. Release Please automatically creates or updates a Release PR.
3. Review the proposed version and changelog.
4. Merge the Release PR.
5. GitHub Release and version tag are created automatically.

### Required GitHub Permissions

To allow Release Please to create pull requests and publish releases:

1. Navigate to repository **Settings**.
2. Select **Actions → General**.
3. Under Workflow permissions, allow read and write permissions as required by the workflow.
4. Enable **Allow GitHub Actions to create and approve pull requests**.
5. Save the changes.

## Technologies

- Python 3.12
- [qrcode](https://pypi.org/project/qrcode/)
- [Pillow](https://pypi.org/project/pillow/)
- [GitHub Actions](https://docs.github.com/en/actions)
- [Release Please](https://github.com/googleapis/release-please)

## License

Add your preferred open-source license here.

