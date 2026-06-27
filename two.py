# import cv2
# from cvzone.HandTrackingModule import HandDetector
# import pyautogui

# # Initialize HandDetector
# detector = HandDetector(detectionCon=0.8, maxHands=1)

# # Start PowerPoint presentation (ensure PowerPoint is already open)
# def start_presentation():
#     pyautogui.hotkey('f5')  # Start presentation

# # Control PowerPoint slides
# def control_presentation(gesture):
#     if gesture == 'closed':  # Close fingers gesture
#         pyautogui.press('right')  # Move to next slide
#     elif gesture == 'open':  # Open fingers gesture
#         pyautogui.press('left')  # Move to previous slide

# # Main function
# def main():
#     cap = cv2.VideoCapture(0)

#     while True:
#         success, img = cap.read()
#         img = cv2.flip(img, 1)  # Flip the image horizontally

#         # Find hand landmarks and draw them on the image
#         img = detector.findHands(img)
#         lmList, _ = detector.findPosition(img)
#         print(lmList)

#         if lmList:
#             # Check for gestures
#             gesture = detector.detectGesture(img)

#             # Control presentation based on gestures
#             if gesture:
#                 control_presentation(gesture)

#         cv2.imshow("Presentation Control", img)
#         if cv2.waitKey(1) & 0xFF == ord('q'):
#             break

#     cap.release()
#     cv2.destroyAllWindows()

# if __name__ == "__main__":
#     start_presentation()  # Start the PowerPoint presentation
#     main()  # Run the main function










import cv2
from cvzone.HandTrackingModule import HandDetector
import pyautogui

# Initialize HandDetector
detector = HandDetector(detectionCon=0.8, maxHands=1)

# Start PowerPoint presentation (ensure PowerPoint is already open)
def start_presentation():
    pyautogui.hotkey('f5')  # Start presentation

# Control PowerPoint slides
def control_presentation(gesture):
    if gesture == 'closed':  # Close fingers gesture
        pyautogui.press('right')  # Move to next slide
    elif gesture == 'open':  # Open fingers gesture
        pyautogui.press('left')  # Move to previous slide

# Main function
def main():
    cap = cv2.VideoCapture(0)

    while True:
        ret, img = cap.read()
        if not ret:
            break
        img = cv2.flip(img, 1)  # Flip the image horizontally

        # Find hand landmarks
        hands, img = detector.findHands(img, flipType=False)

        if hands:
            hand = hands[0]  # Assuming only one hand is detected
            lmList = hand["lmList"]

            # Detect open or closed hand
            if lmList:
                fingers = detector.fingersUp(hand)
                if fingers == [0, 0, 0, 0, 0]:  # All fingers closed
                    control_presentation('closed')
                elif fingers == [1, 1, 1, 1, 1]:  # All fingers open
                    control_presentation('open')

        cv2.imshow("Presentation Control", img)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    start_presentation()  # Start the PowerPoint presentation
    main()  # Run the main function
