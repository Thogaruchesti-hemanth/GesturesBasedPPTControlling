import cv2
import os
from cvzone.HandTrackingModule import HandDetector
import pyautogui
import time 


width,height=int(120*1.2),int(213*1.2)


detector= HandDetector(detectionCon=0.8,maxHands=1)

cap=cv2.VideoCapture(0)

cooldown_duration =2.0
cooldown_timer=time.time()

def control_presentation(gesture):
    if gesture == 'closed':  # Close fingers gesture
        pyautogui.press('right')  # Move to next slide
    elif gesture == 'open':  # Open fingers gesture
        pyautogui.press('left')  # Move to previous slide
    elif gesture =="fullScreen":
        pyautogui.hotkey('f5')



while True : 
    #reading images from here 
    success, img =cap.read()

    #flip the camera horizontally for the correct hand showing 
    img =cv2.flip(img,1)

  

    #it is for dectecting the hand sign in the image 
    hands , img =detector.findHands(img)

    if hands and time.time()- cooldown_timer > cooldown_duration:
        hand=hands[0] 
        fingers = detector.fingersUp(hand)
        if fingers == [0, 0, 0, 0, 0]:  # All fingers closed
            control_presentation('closed')
            cooldown_timer=time.time()
        elif fingers == [1, 1, 1, 1, 1]:  # All fingers open
            control_presentation('open')
            cooldown_timer=time.time()
        elif fingers ==[0,1,0,0,0] :
            control_presentation("fullScreen")
            cooldown_timer=time.time()

        
       

        print(fingers)
    cv2.imshow("Image",img)
    key=cv2.waitKey(1)
    if key==ord('q'):
        break

cap.read()
cap.destroyAllWindows()




























# frame = cv2.resize(frame, (0, 0), fx=2, fy=2)  # Adjust scaling as needed

#     # Display the frame in full screen
#     cv2.namedWindow("FullScreen", cv2.WND_PROP_FULLSCREEN)
#     cv2.setWindowProperty("FullScreen", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
#     cv2.imshow("FullScreen", frame)

