# Specification: QR Generator

## Goal
Provide a web interface to generate and download QR codes based on user input.

## Requirements

### R1: Web Interface
- The application must serve a single-page UI.
- Input field for text/name.
- Action button "Generate QR".
- Display area for the generated QR image.
- Download link/button for the generated image.

### R2: Backend API
- **Endpoint:** `GET /generate`
- **Parameters:** `name` (string, required)
- **Response:** Image data (PNG format).
- **Behavior:** Encodes the provided string into a valid QR code.

### R3: Technical Constraints
- Use FastAPI for the server.
- Use `qrcode` library for generation.
- Support static file hosting for the frontend.

## Verification
- `test_qr_generation`: Verify the `/generate` endpoint returns a valid image for a given input.
- `test_index_served`: Verify the root path serves the HTML index.
