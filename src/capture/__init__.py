def capture_screen():
    from PIL import ImageGrab, Image
    import base64
    import io

    # Importiting capture configurations
    from config import MAX_IMAGE_SIZE, JPEG_QUALITY

    img = ImageGrab.grab()
    img.thumbnail(MAX_IMAGE_SIZE, Image.Resampling.BILINEAR)

    buffer = io.BytesIO()
    img.save(
        buffer,
        format="JPEG",
        quality=JPEG_QUALITY,
        optimize=True,
        subsampling=2
    )

    return base64.b64encode(buffer.getvalue()).decode("utf-8")