import qrcode
import io
from fastapi import FastAPI, Response, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path

app = FastAPI()

# Mount static files for the frontend
static_dir = Path(__file__).parent / "static"
app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")

VIEWER_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>3D Name Viewer</title>
    <style>
        body {{
            background: radial-gradient(circle at center, #1a1a2e 0%, #000000 100%);
            color: #fff;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
            overflow: hidden;
            font-family: 'Inter', -apple-system, sans-serif;
        }}
        .scene {{
            perspective: 1200px;
        }}
        .text-3d {{
            font-size: 8rem;
            font-weight: 900;
            color: #0071e3;
            text-transform: uppercase;
            letter-spacing: 5px;
            transform-style: preserve-3d;
            animation: floating 6s infinite ease-in-out;
            /* Multi-layer shadow for 3D extrusion effect */
            text-shadow: 
                0 1px 0 #005bb5,
                0 2px 0 #005bb5,
                0 3px 0 #005bb5,
                0 4px 0 #005bb5,
                0 5px 0 #005bb5,
                0 6px 0 #005bb5,
                0 7px 0 #005bb5,
                0 8px 0 #005bb5,
                0 9px 0 #005bb5,
                0 10px 0 #005bb5,
                0 11px 0 rgba(0,0,0,0.4),
                0 22px 30px rgba(0,0,0,0.6);
        }}
        @keyframes floating {{
            0% {{ 
                transform: rotateY(-20deg) rotateX(15deg) translateY(0px); 
            }}
            50% {{ 
                transform: rotateY(20deg) rotateX(-15deg) translateY(-30px); 
                text-shadow: 
                    0 1px 0 #005bb5,
                    0 -2px 0 #005bb5,
                    0 -3px 0 #005bb5,
                    0 -4px 0 #005bb5,
                    0 -5px 0 #005bb5,
                    0 11px 0 rgba(0,0,0,0.4),
                    0 35px 50px rgba(0,0,113,0.3);
            }}
            100% {{ 
                transform: rotateY(-20deg) rotateX(15deg) translateY(0px); 
            }}
        }}
        /* Responsive scaling */
        @media (max-width: 600px) {{
            .text-3d {{ font-size: 4rem; }}
        }}
    </style>
</head>
<body>
    <div class="scene">
        <div class="text-3d">{name}</div>
    </div>
</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
async def read_index():
    index_path = static_dir / "index.html"
    return index_path.read_text()

@app.get("/view", response_class=HTMLResponse)
async def view_name(name: str):
    return VIEWER_TEMPLATE.format(name=name)

@app.get("/generate")
async def generate_qr(name: str, request: Request):
    # Construct the viewer URL dynamically
    viewer_url = str(request.url_for("view_name")).split("?")[0] + f"?name={name}"
    
    # Create QR code with the URL
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(viewer_url)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Save to bytes
    img_byte_arr = io.BytesIO()
    img.save(img_byte_arr, format='PNG')
    img_byte_arr.seek(0)
    
    return Response(content=img_byte_arr.getvalue(), media_type="image/png")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
