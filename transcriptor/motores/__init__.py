from transcriptor.motores.paddle import MotorPaddle
from transcriptor.motores.tesseract import MotorTesseract
from transcriptor.motores.trocr import MotorTrOCR

MOTORES = {}
for clase in [MotorTesseract, MotorPaddle, MotorTrOCR]:
    MOTORES[clase.nombre] = clase
