# System Design: Spec-Driven QR Generator
**Author:** Gemini CLI
**Version:** 1.0.0

## 1. Architectural Overview
The system follows a client-server architecture using a RESTful API for generation and a single-page application (SPA) for the interface.

## 2. Backend Design (Python/FastAPI)
- **Component:** `QRGeneratorService`
- **Library:** `qrcode` with PIL/Pillow backend.
- **API Strategy:** Stateless GET requests with query parameters. This ensures the URL itself can be used as a direct download link.
- **Performance:** QR codes are generated in-memory using `io.BytesIO` to avoid disk I/O latency.

## 3. Frontend Design (HTML/CSS/JS)
- **Style Language:** Modern CSS with Flexbox for centered layouts.
- **UX Workflow:**
  1. User enters text.
  2. Frontend sends request to `/generate`.
  3. Frontend updates `<img>` source and `<a>` download attribute simultaneously.
  4. Visual feedback provided via hidden-to-visible transitions.

## 4. Security & Validation
- Input sanitization via URL encoding.
- Response headers set to `image/png` to ensure browser compatibility.
