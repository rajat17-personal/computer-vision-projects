# save as click_calibrate.py and run: python click_calibrate.py --video finalProject/vehicles.mp4
import cv2, argparse
import numpy as np

ap = argparse.ArgumentParser(); ap.add_argument("--video", required=True)
args = ap.parse_args()

cap = cv2.VideoCapture(args.video); ok, frame = cap.read(); cap.release()
pts=[]; disp=frame.copy()

def on_mouse(event, x, y, flags, param):
    global pts, disp
    if event==cv2.EVENT_LBUTTONDOWN and len(pts)<4:
        pts.append((x,y))
        cv2.circle(disp,(x,y),5,(0,255,0),-1)
        cv2.putText(disp, str(len(pts)), (x+6,y-6), cv2.FONT_HERSHEY_SIMPLEX, 0.6,(0,255,0),2)

cv2.namedWindow("click 4 pts (clockwise) on road plane")
cv2.setMouseCallback("click 4 pts (clockwise) on road plane", on_mouse)

while True:
    cv2.imshow("click 4 pts (clockwise) on road plane", disp)
    k=cv2.waitKey(10)
    if k==27 or len(pts)==4: break
cv2.destroyAllWindows()

print("image_points:", ";".join([f"{x},{y}" for x,y in pts]))
# Example world rectangle (meters). Adjust to your scene:
# width ~ lane_count*3.7; depth ~ 60-120 m
print('world_points: 0,0;24,0;24,80;0,80')
