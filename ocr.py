from csv import reader
import easyocr
import cv2
from matplotlib import pyplot as plt
import numpy as np
 
import utils.transport
import utils.session
IMAGE_PATH = 'surf.png'

reader= easyocr.Reader(['en'],gpu=False)
result = reader.readtext(IMAGE_PATH)
result