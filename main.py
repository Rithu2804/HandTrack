import cv2
import math
import mediapipe as mp
import pyautogui
import time

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

screen_width,screen_height=pyautogui.size()

cap = cv2.VideoCapture(0)
PALM_IDS=[0,5,9,13,17]
DEAD_ZONE=10
cap.set(3,640)
cap.set(4,480)
PINCH_THRESHOLD=30
def main():
    prev_x,prev_y=screen_width//2,screen_height//2
    if not cap.isOpened():
            print("Camera not opened. Check camera index!")
            return
    with mp_hands.Hands(
        max_num_hands=1,
        min_detection_confidence=0.7,
        min_tracking_confidence=0.7,
    )as hands:
        while True:
            attempt=0
            success,img=cap.read()
            while not success and attempt<5:
                time.sleep(0.2)
                success,img=cap.read()
                attempt+=1
            if not success:
                print("Failed to read from frame")
                break 
            img=cv2.flip(img,1)
            h,w,_=img.shape
            rgb=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
            results=hands.process(rgb)

            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    index_tip=hand_landmarks.landmark[8]
                    thumb_tip=hand_landmarks.landmark[4]

                    cx=sum(hand_landmarks.landmark[id].x for id in PALM_IDS)/len(PALM_IDS)
                    cy=sum(hand_landmarks.landmark[id].x for id in PALM_IDS)/len(PALM_IDS) 
                    screen_x=int(cx*screen_width)
                    screen_y=int(cy*screen_height)
                    dx=screen_x-prev_x
                    dy=screen_y-prev_y
                    if(math.hypot(dx,dy)>DEAD_ZONE):
                        pyautogui.moveTo(screen_x,screen_y,duration=0)
                        prev_x=screen_x
                        prev_y=screen_y 
                    ix,iy=int(index_tip.x*w),int(index_tip.y*h)
                    tx,ty=int(thumb_tip.x*w),int(thumb_tip.y*h)
                    pinch_distance=math.hypot(ix-tx,iy-ty)
                    if pinch_distance<PINCH_THRESHOLD:
                        pyautogui.click()    

            cv2.imshow("Image",img) 
            if cv2.waitKey(1)& 0xFF==ord('q'):
                break
    cap.release()
    cv2.destroyAllWindows()  

if __name__=="__main__":
    main()    