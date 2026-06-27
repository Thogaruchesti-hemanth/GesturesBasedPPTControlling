import cv2
import numpy as np
import pyautogui
import time

# Function to detect hand gestures using OpenCV
def detect_gestures():
    cap = cv2.VideoCapture(0)  # Initialize camera
    while True:
        ret, frame = cap.read()
        frame=cv2.flip(frame,1)
        if not ret:
            break
        
        # Convert frame to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect hand contours
        _, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY_INV+cv2.THRESH_OTSU)
        contours, _ = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        
        # Find the largest contour (presumably the hand)
        if contours:
            hand_contour = max(contours, key=cv2.contourArea)
            
            # Get hand centroid
            M = cv2.moments(hand_contour)
            cx = int(M['m10'] / M['m00'])
            cy = int(M['m01'] / M['m00'])
            
            # Perform action based on hand position
            if cx < 200:  # Move to previous slide
                pyautogui.hotkey('left')
                print("Previous slide")
            elif cx > 400:  # Move to next slide
                pyautogui.hotkey('right')
                print("Next slide")
        
        cv2.imshow('Hand Gestures', frame)
        
        # Exit on 'q' key press
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()

# Main function
if __name__ == "__main__":
    pyautogui.PAUSE = 0.5  # Add a short delay to allow time for PowerPoint to respond
    detect_gestures()
