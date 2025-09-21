import cv2
import cv2.aruco as aruco
import numpy as np

alto_canvas, ancho_canvas = 600, 800
color_blanco = (255, 255, 255)

aruco_dict = aruco.getPredefinedDictionary(aruco.DICT_4X4_50)
id_marcador = 23
tam_marcador = 100

x_offset = 150  # posición inicial
y_offset = 200

cv2.namedWindow("Canvas con ArUco", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Canvas con ArUco", ancho_canvas, alto_canvas)

while True:
    blank_canvas = np.full((alto_canvas, ancho_canvas, 3), color_blanco, dtype=np.uint8)

    marker_img = aruco.generateImageMarker(aruco_dict, id_marcador, tam_marcador)
    marker_bgr = cv2.cvtColor(marker_img, cv2.COLOR_GRAY2BGR)

    # Pegar marcador en la posición actual
    blank_canvas[y_offset:y_offset+tam_marcador, x_offset:x_offset+tam_marcador] = marker_bgr

    cv2.imshow("Canvas con ArUco", blank_canvas)

    key = cv2.waitKey(30) & 0xFF

    # Código flecha derecha en Linux suele ser 83 o 2555904 pero cv2.waitKey no da valores tan grandes.
    # Aquí usamos 83 (a veces funciona), o para mayor seguridad, detecta tecla especial con un poco más de lógica.

    if key == 27:  # ESC para salir
        break

    # Detectar flecha derecha:
    # En algunos sistemas, la flecha derecha no se detecta con cv2.waitKey directo
    # Pero si usas terminal normal con GUI, suele devolver 83 para derecha
    if key == 83:  
        # Mover a la derecha sin pasarse del canvas
        if x_offset + tam_marcador + 10 < ancho_canvas:
            x_offset += 10

cv2.destroyAllWindows()
