import cv2, argparse, re, os

def parse_time(s):
    # "mm:ss", "hh:mm:ss", or float seconds
    if re.match(r"^\d+(\.\d+)?$", s): return float(s)
    parts = [float(p) for p in s.split(":")]
    if len(parts) == 2:  # mm:ss
        m, s = parts
        return 60*m + s
    if len(parts) == 3:  # hh:mm:ss
        h, m, s = parts
        return 3600*h + 60*m + s
    raise ValueError("Bad time format")

ap = argparse.ArgumentParser()
ap.add_argument("--video", required=True)
ap.add_argument("--out", default="frame.png")
ap.add_argument("--at-frame", type=int, help="0-based frame index")
ap.add_argument("--at", help='timestamp like "8.5", "00:00:08.5", or "02:15"')
args = ap.parse_args()

cap = cv2.VideoCapture(args.video)
if not cap.isOpened(): raise SystemExit(f"Cannot open {args.video}")
fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

if args.at is not None and args.at_frame is not None:
    raise SystemExit("Use only one of --at or --at-frame")

if args.at is not None:
    t = parse_time(args.at)
    target = int(round(t * fps))
elif args.at_frame is not None:
    target = args.at_frame
else:
    target = 0  # default: first frame

target = max(0, min(target, max(0, total-1)))
cap.set(cv2.CAP_PROP_POS_FRAMES, target)
ok, frame = cap.read()
cap.release()
if not ok: raise SystemExit("Failed to read that frame")

# Save (PNG is lossless, good for clicking homography points)
cv2.imwrite(args.out, frame)
h, w = frame.shape[:2]
print(f"Saved {args.out} (frame {target}/{total}, {w}x{h}, fps={fps:.3f})")
