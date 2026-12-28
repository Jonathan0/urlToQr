# URL to QR Code Generator

A Python application that converts one or multiple URLs into QR code images. It supports local execution and automated QR code generation through GitHub Actions.

## Features

- Convert single or multiple URLs into QR code images.
- Accept multiple URLs separated by semicolons (`;`).
- Validate HTTP and HTTPS URLs.
- Generate a separate PNG image for each URL.
- Use high error correction for improved QR code readability.
- Save generated QR codes in an organized output directory.
- Generate QR codes through GitHub Actions without requiring a local Python environment.
- Display generation results and downloadable artifact links in the GitHub Actions Summary.
- Download all generated QR codes as a single ZIP artifact.
- Automate version management and GitHub releases using Release Please.

## Project Structure

```text
.
├── main.py
├── requirements.txt
├── output/
│   └── qr_codes/
│       ├── qr_code_001.png
│       ├── qr_code_002.png
│       └── ...
├── .github/
│   └── workflows/
│       ├── run-python.yml
│       └── release-please.yml
├── CHANGELOG.md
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

Install dependencies:

```bash
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt
```

## Generate QR Codes Locally

The application reads URLs from the `QR_URLS` environment variable.

Multiple URLs must be separated by semicolons (`;`).

### Example: Generate Multiple QR Codes

**macOS / Linux:**

```bash
export QR_URLS="https://www.google.com;https://www.github.com;https://www.openai.com"

python3 main.py
```

**Windows PowerShell:**

```powershell
$env:QR_URLS = "https://www.google.com;https://www.github.com;https://www.openai.com"

python main.py
```

### Generated Output

Each URL generates an individual PNG image.

```text
output/
└── qr_codes/
    ├── qr_code_001.png
    ├── qr_code_002.png
    └── qr_code_003.png
```

The generated filenames use sequential numbering based on the input URL order.

### URL Validation

The application validates each URL before generating QR codes.

Only HTTP and HTTPS URLs are accepted.

For example:

- `https://www.google.com` — Valid
- `http://www.example.com` — Valid
- `ftp://example.com` — Invalid
- `example.com` — Invalid

All URLs are validated before image generation begins.

## Generate QR Codes Using GitHub Actions

This project provides a GitHub Actions workflow to generate multiple QR codes directly from your GitHub repository.

### Workflow: Generate QR Codes

**Workflow file:** `.github/workflows/run-python.yml`

**Trigger:** Manual execution (`workflow_dispatch`).

### Input Parameters

The workflow accepts the following input:

| Input | Description | Required |
|---|---|---|
| `urls` | Multiple URLs separated by semicolons (`;`) | Yes |

### Example Input

```text
https://www.google.com;https://www.github.com;https://www.openai.com;https://www.python.org
```

### How to Run

1. Open your GitHub repository.
2. Navigate to the **Actions** tab.
3. Select **Generate QR Codes**.
4. Click **Run workflow**.
5. Enter multiple URLs separated by semicolons (`;`).
6. Click **Run workflow** to start the job.

### Workflow Execution Steps

The GitHub Actions workflow automatically:

1. Checks out the repository.
2. Sets up Python 3.12.
3. Installs dependencies from `requirements.txt`.
4. Reads the supplied URLs from the `QR_URLS` environment variable.
5. Splits the input into individual URLs using semicolons.
6. Validates all URLs.
7. Generates one QR code PNG image for each URL.
8. Uploads all generated images as a GitHub Actions artifact.
9. Publishes generation results and artifact download information in the workflow Summary.

### Generated Artifacts

All generated QR code images are stored under:

```text
output/qr_codes/
```

Example:

```text
qr_code_001.png
qr_code_002.png
qr_code_003.png
qr_code_004.png
```

The workflow uploads the entire directory as one artifact:

**Artifact name:** `generated-qr-codes`

**Retention period:** 7 days.

To download the generated images:

1. Open the completed GitHub Actions workflow run.
2. Navigate to the Artifacts section or use the download link in the workflow Summary.
3. Download `generated-qr-codes`.
4. Extract the ZIP file to access the individual PNG images.

### GitHub Actions Summary

After successful execution, the workflow Summary displays:

- Total number of generated QR codes.
- Original input URLs.
- Corresponding QR code image filenames.
- A downloadable link to the complete QR code artifact.

This makes it easy to track and retrieve generated QR codes without browsing the workflow logs.

## Automated GitHub Releases

This repository uses [Release Please](https://github.com/googleapis/release-please) to automate version management and GitHub releases.

**Workflow file:** `.github/workflows/release-please.yml`

**Trigger:** Push to the `main` branch.

### How Release Please Works

Release Please analyzes Conventional Commit messages pushed to the `main` branch.

It automatically creates or updates a Release Pull Request containing:

- Updated project version.
- Generated or updated `CHANGELOG.md`.
- Release notes.

Once the Release Pull Request is reviewed and merged, Release Please automatically creates the corresponding GitHub Release and version tag.

### Conventional Commit Examples

Use Conventional Commit messages when committing changes.

| Commit Type | Example | Release Impact |
|---|---|---|
| `feat:` | `feat: support multiple URL input` | Minor |
| `fix:` | `fix: correct QR code output path` | Patch |
| `feat!:` | `feat!: change QR generation interface` | Major |
| `docs:` | `docs: update README` | No release by default |
| `chore:` | `chore: update dependencies` | No release by default |

### Release Process

1. Push commits to `main`.
2. Release Please automatically creates or updates a Release Pull Request.
3. Review the proposed version and changelog.
4. Merge the Release Pull Request.
5. GitHub Release and version tag are created automatically.

### Required GitHub Permissions

To allow Release Please to create pull requests and publish releases:

1. Navigate to repository **Settings**.
2. Select **Actions → General**.
3. Under Workflow permissions, enable **Read and write permissions**.
4. Enable **Allow GitHub Actions to create and approve pull requests**.
5. Save the changes.

The Release Please workflow also requires the appropriate permissions:

```yaml
permissions:
  contents: write
  pull-requests: write
  issues: write
```

## Technologies

- **Python 3.12** – Application runtime.
- **qrcode** – QR code generation.
- **Pillow** – PNG image processing.
- **GitHub Actions** – Automated QR code generation and CI/CD.
- **Release Please** – Automated version management and releases.
