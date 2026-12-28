import os
from urllib.parse import urlparse

import qrcode


def generate_qr_code(url):
    # Validate URL
    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError("Please provide a valid HTTP or HTTPS URL.")

    # Generate QR code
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

    # Save output image
    os.makedirs("output", exist_ok=True)

    output_file = "output/qr_code.png"
    img.save(output_file)

    print("QR code generated successfully!")
    print(f"Input URL: {url}")
    print(f"Output image: {output_file}")


if __name__ == "__main__":
    url = os.environ.get("QR_URL", "").strip()

    if not url:
        raise ValueError("QR_URL environment variable is missing.")

    generate_qr_code(url)


