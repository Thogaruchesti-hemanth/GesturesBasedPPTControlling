import cv2
import os
from cvzone.HandTrackingModule import HandDetector
import pyautogui
import time 

#width and height for the camera 
width,height=int(120*1.2),int(213*1.2)


#folder of the iamges 
# folderPath="Presentation"


#camera adjust frame 
cap=cv2.VideoCapture(0)
# cap.set(3,width)
# cap.set(4,height)

#path for the images  and sorted by the length 
# pathImages=sorted(os.listdir(folderPath),key=len)
# print([pathImages])

#if we change it number the image will be change
# imgNumber=0

#height and with for the camera in the slide
# hs,ws =int(120*1.2),int(213*1.2)

#hand dectector 
#0.8 is the efficiency and no of hands should dectect will be declared here 
detector= HandDetector(detectionCon=0.8,maxHands=1)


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

    #it is used to show the image slide 
    # pathFullImage=os.path.join(folderPath,pathImages[imgNumber])
    # imgcurrent=cv2.imread(pathFullImage)
    # imgcurrent=cv2.resize(frame, (0, 0), fx=2, fy=2)
    # cv2.namedWindow("FullScreen", cv2.WND_PROP_FULLSCREEN)
    # cv2.setWindowProperty("FullScreen", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
    #it is used to show the camera in the slides 
    # imgsmall=cv2.resize(img,(ws,hs))
    # h,w,_ = imgcurrent.shape
    # imgcurrent[0:hs,w-ws:w]= imgsmall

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

        
        # if fingers==[0,0,0,0,0] : 
        #     imgNumber=imgNumber+1
        #     pathFullImage=os.path.join(folderPath,pathImages[imgNumber])
        #     imgcurrent=cv2.imread(pathFullImage)
        #     cooldown_timer=time.time()

        # if fingers==[1,1,1,1,1] :
        #      imgNumber=imgNumber-1
        #      pathFullImage=os.path.join(folderPath,pathImages[imgNumber])
        #      imgcurrent=cv2.imread(pathFullImage)
        #      cooldown_timer=time.time()

        print(fingers)
    cv2.imshow("Image",img)
    # cv2.imshow("slide",imgcurrent)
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

