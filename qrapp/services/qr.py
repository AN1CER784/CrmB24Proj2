import base64
import io

import qrcode


def make_qr_base64(url: str) -> str:
    """
    Генерируем QR-код и возвращаем base64>.
    """

    qr_img = qrcode.make(url)
    buf = io.BytesIO()
    qr_img.save(buf, format="PNG")
    img_data = buf.getvalue()
    buf.close()
    qr_base64 = base64.b64encode(img_data).decode()
    return qr_base64
