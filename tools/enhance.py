"""Straighten (roll + keystone/converging verticals) and enhance interior photos.
usage: python3 enhance.py in.jpg out.jpg  -> prints the corrections applied"""
import sys, math
import cv2, numpy as np

def vertical_segments(img):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    H, W = g.shape
    sc = 1000 / max(H, W); g = cv2.resize(g, (round(W * sc), round(H * sc)), interpolation=cv2.INTER_AREA)
    h, w = g.shape
    lsd = cv2.createLineSegmentDetector(cv2.LSD_REFINE_STD)
    lines = lsd.detect(g)[0]
    out = []
    if lines is None:
        return out
    for x1, y1, x2, y2 in lines.reshape(-1, 4).tolist():
        if y1 > y2: x1, y1, x2, y2 = x2, y2, x1, y1
        dy = y2 - y1; L = math.hypot(x2 - x1, dy)
        if dy <= 0 or L < h * 0.07: continue
        th = math.atan2(x1 - x2, dy)
        if abs(th) < math.radians(8):
            out.append((th, ((x1 + x2) / 2 - w / 2) / (w / 2), L))
    return out

def fit(segs):
    if len(segs) < 6: return 0.0, 0.0
    th = np.array([s[0] for s in segs]); u = np.array([s[1] for s in segs]); w = np.array([s[2] for s in segs])
    A = np.vstack([np.ones_like(u), u]).T * np.sqrt(w)[:, None]
    r, k = np.linalg.lstsq(A, th * np.sqrt(w), rcond=None)[0]
    # robust: one refit without outliers
    res = np.abs(th - (r + k * u)); keep = res < np.percentile(res, 75) + 1e-6
    if keep.sum() >= 4:
        A2 = A[keep]; r, k = np.linalg.lstsq(A2, (th * np.sqrt(w))[keep], rcond=None)[0]
    return float(r), float(k)

def straighten(img):
    H, W = img.shape[:2]
    segs = vertical_segments(img)
    r, k = fit(segs)
    notes = []
    if len(segs) < 15 or abs(r) > math.radians(3.5):       # not enough reliable verticals -> leave geometry alone
        return img, notes
    if len(segs) < 25 or abs(k) > math.radians(5):
        k = 0.0
    if abs(r) > math.radians(0.4):
        ang = math.degrees(r)                                 # rotate so tops move back
        s = abs(math.cos(r)) + abs(math.sin(r)) * max(W / H, H / W)
        M = cv2.getRotationMatrix2D((W / 2, H / 2), ang, s)
        img = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        notes.append(f"levelled {ang:+.1f}°")
    if abs(k) > math.radians(0.4):
        kk = k * 0.8                                          # 80% correction looks natural
        d = H * math.tan(kk)
        src = np.float32([[-d, 0], [W + d, 0], [W, H], [0, H]])
        if d > 0:                                             # diverging: shrink bottom instead of growing top
            src = np.float32([[0, 0], [W, 0], [W - d, H], [d, H]])
        dst = np.float32([[0, 0], [W, 0], [W, H], [0, H]])
        img = cv2.warpPerspective(img, cv2.getPerspectiveTransform(src, dst), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        notes.append(f"fixed converging verticals {math.degrees(kk):+.1f}°")
    return img, notes

def enhance(img):
    # light denoise
    img = cv2.fastNlMeansDenoisingColored(img, None, 3, 3, 7, 21)
    # partial grey-world white balance
    f = img.astype(np.float32); m = f.reshape(-1, 3).mean(0); gain = m.mean() / m
    f *= 1 + 0.0 * (gain - 1)   # white balance off: keeps warm sunsets/lamp light
    img = np.clip(f, 0, 255).astype(np.uint8)
    # local contrast (CLAHE on L), blended
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB); L, A, B = cv2.split(lab)
    L2 = cv2.createCLAHE(clipLimit=1.8, tileGridSize=(8, 8)).apply(L)
    L = cv2.addWeighted(L, 0.45, L2, 0.55, 0)
    # lift shadows slightly
    lut = np.array([min(255, int(255 * ((i / 255) ** 0.94))) for i in range(256)], np.uint8); L = cv2.LUT(L, lut)
    img = cv2.cvtColor(cv2.merge([L, A, B]), cv2.COLOR_LAB2BGR)
    # vibrance +10%
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * (1 + 0.10 * (1 - hsv[..., 1] / 255)), 0, 255)
    img = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
    # unsharp mask
    blur = cv2.GaussianBlur(img, (0, 0), 1.3)
    img = cv2.addWeighted(img, 1.55, blur, -0.55, 0)
    return img

if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    im = cv2.imread(src, cv2.IMREAD_COLOR)
    H, W = im.shape[:2]
    if max(H, W) < 2000:
        s = 2000 / max(H, W); im = cv2.resize(im, (round(W * s), round(H * s)), interpolation=cv2.INTER_LANCZOS4)
    im, notes = straighten(im)
    im = enhance(im)
    cv2.imwrite(dst, im, [cv2.IMWRITE_JPEG_QUALITY, 94])
    print(src.split('/')[-1], '->', '; '.join(notes) or 'already straight')
