
import os
from urllib.parse import urlparse

import qrcode


def validate_url(url):
    """Validate HTTP or HTTPS URL."""
    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError(f"Invalid URL: {url}")

    return True


def generate_qr_code(url, output_file):
    """Generate and save a QR code image."""

    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4
    )

    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(
        fill_color="black",
        back_color="white"
    )

    img.save(output_file)

    print(f"QR code generated: {output_file}")


def main():
    # Read multiple URLs from environment variable
    urls_input = os.environ.get("QR_URLS", "").strip()

    if not urls_input:
        raise ValueError("QR_URLS environment variable is missing.")

    # Accept one URL per line
    urls = [
        url.strip()
        for url in urls_input.splitlines()
        if url.strip()
    ]

    if not urls:
        raise ValueError("No URLs provided.")

    # Validate all URLs before generating images
    for url in urls:
        validate_url(url)

    # Create output directory
    output_dir = "output/qr_codes"
    os.makedirs(output_dir, exist_ok=True)

    print(f"Generating {len(urls)} QR code(s)...")

    # Generate individual QR code images
    for index, url in enumerate(urls, start=1):
        output_file = os.path.join(
            output_dir,
            f"qr_code_{index:03d}.png"
        )

        generate_qr_code(url, output_file)

    print("\nQR code generation completed!")
    print(f"Total QR codes generated: {len(urls)}")
    print(f"Output directory: {output_dir}")


if __name__ == "__main__":
    main()
